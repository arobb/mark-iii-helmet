#!/usr/bin/env python3
# Copyright 2026 Andy Robb
# SPDX-License-Identifier: Apache-2.0
"""Exclusive, expiring claims for agents that share a git remote.

  claim.py run     T-014 [path:<file> ...] -- <command>
                                       claim all, renew while it runs, release at exit
  claim.py claim   T-014                take a claim, or renew one you hold
  claim.py check   T-014                exit 0 only if you still hold it
  claim.py release T-014
  claim.py list

A resource is any string, such as a task ID, or path:<file> for an unmergeable file.
Exit codes are 0 for yes, 1 for no (someone else has it, or you lost it) and
2 for an error.
`run` returns the command's own exit code, or 1 if a claim was refused or lost.
The command must cover the whole task through merge, because claims end when it does.

Each claim is one ref on the remote. Every write says which value it expects to
replace (--force-with-lease), so when agents race, the remote accepts only one.
claim.py never changes main. Expiry compares clocks, so keep machines in sync.

Environment: AGENT_ID (required except for run and list; must be unique),
CLAIM_REMOTE (origin), CLAIM_PREFIX (refs/claims/).
"""
import argparse
import hashlib
import json
import os
import signal
import subprocess
import sys
import time
import uuid

REMOTE = os.environ.get("CLAIM_REMOTE", "origin")
PREFIX = os.environ.get("CLAIM_PREFIX", "refs/claims/")


class Error(Exception):
    pass


def git(*args, stdin="", ok=(0,)):
    try:
        p = subprocess.run(["git", *args], input=stdin, text=True,
                           capture_output=True, timeout=60)
    except subprocess.TimeoutExpired:
        raise Error(f"git {args[0]} timed out")
    if p.returncode not in ok:
        raise Error(f"git {args[0]}: {p.stderr.strip()}")
    return p.stdout.strip()


def ref_for(resource):
    return PREFIX + hashlib.sha256(resource.encode()).hexdigest()[:20]


def remote_refs(pattern):
    """Map of ref name to commit id on the remote."""
    lines = git("ls-remote", REMOTE, pattern).splitlines()
    return {ref: sha for sha, ref in (line.split("\t") for line in lines)}


def read(ref, sha):
    git("fetch", "-q", "--no-write-fetch-head", REMOTE, ref)
    return json.loads(git("log", "-1", "--format=%B", sha))


def swap(ref, old, new):
    """Replace old with new on the remote. False if someone else got there first.

    An empty old means the ref must not exist. An empty new deletes it.
    """
    try:
        git("push", "-q", f"--force-with-lease={ref}:{old}", REMOTE, f"{new}:{ref}")
        return True
    except Error:
        now = remote_refs(ref).get(ref, "")
        if now == new:       # the push succeeded, but the reply was lost
            return True
        if now != old:
            return False
        raise                # nothing changed, so this was a real failure


def current(resource):
    """(commit id, claim) for a resource, or ("", None) if unclaimed."""
    ref = ref_for(resource)
    sha = remote_refs(ref).get(ref, "")
    return (sha, read(ref, sha)) if sha else ("", None)


def held_by(claim, owner):
    return bool(claim) and claim["owner"] == owner and claim["expires"] > time.time()


def take(resource, owner, ttl):
    """Claim or renew. Returns (True, expiry) or (False, who has it)."""
    sha, claim = current(resource)
    if claim and claim["owner"] != owner and claim["expires"] > time.time():
        return False, claim["owner"]
    expires = time.time() + ttl
    body = json.dumps({"resource": resource, "owner": owner,
                       "expires": expires, "nonce": uuid.uuid4().hex})
    commit = git("-c", "user.name=claims", "-c", "user.email=claims@localhost",
                 "commit-tree", "-m", body, git("mktree"))
    return (True, expires) if swap(ref_for(resource), sha, commit) else (False, "another agent")


def release(resource, owner):
    sha, claim = current(resource)
    return bool(claim) and claim["owner"] == owner and swap(ref_for(resource), sha, "")


def stop(child):
    """Stop the command and anything it started."""
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(child.pid, sig)
            child.wait(timeout=10)
        except (ProcessLookupError, PermissionError):  # process is gone (macOS raises PermissionError)
            return
        except subprocess.TimeoutExpired:
            pass


def release_all(resources, owner):
    for r in resources:
        try:
            release(r, owner)
        except Error as e:
            print(f"release failed, {r} will expire: {e}", file=sys.stderr)


def renew_all(resources, owner, ttl):
    """Renew claims that are still ours. Never quietly take one back."""
    for r in resources:
        if not held_by(current(r)[1], owner) or not take(r, owner, ttl)[0]:
            print(f"lost claim on {r}, stopping", file=sys.stderr)
            return False
    return True


def run(resources, owner, ttl, command):
    child, taken = None, []
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try:
        renewed = time.time()
        for r in resources:      # take all or none without waiting, to avoid deadlock
            ok, info = take(r, owner, ttl)
            if not ok:
                print(f"refused: {r} is held by {info}", file=sys.stderr)
                return 1
            taken.append(r)
        child = subprocess.Popen(command, start_new_session=True,
                                 env={**os.environ, "AGENT_ID": owner})
        while True:
            try:
                return child.wait(timeout=ttl / 4)
            except subprocess.TimeoutExpired:
                pass
            started = time.time()
            try:
                if not renew_all(taken, owner, ttl):
                    return 1
                renewed = started
            except Error as e:   # on network errors, run until claims near expiry
                print(f"renew failed: {e}", file=sys.stderr)
                if time.time() + ttl / 4 >= renewed + ttl:
                    print("claims about to expire, stopping", file=sys.stderr)
                    return 1
    finally:
        if child:
            stop(child)
        release_all(taken, owner)


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", choices=["run", "claim", "check", "release", "list"])
    p.add_argument("resource", nargs="*")
    p.add_argument("--ttl", type=float, default=30, help="minutes (default 30)")
    argv = sys.argv[1:]
    command = []
    if "--" in argv:
        cut = argv.index("--")
        argv, command = argv[:cut], argv[cut + 1:]
    a = p.parse_args(argv)
    ttl, owner = a.ttl * 60, os.environ.get("AGENT_ID", "")

    if a.action == "list":
        for ref, sha in remote_refs(PREFIX + "*").items():
            c = read(ref, sha)
            left = (c["expires"] - time.time()) / 60
            print(f"{c['resource']}\t{c['owner']}\t"
                  + (f"{left:.0f} min left" if left > 0 else "expired"))
        return 0
    if not a.resource:
        p.error("a resource is required")
    if a.action == "run":
        if not command:
            p.error("run needs a command after --")
        # The suffix keeps two runs apart even if they share an AGENT_ID.
        return run(a.resource, f"{owner or 'agent'}-{uuid.uuid4().hex[:8]}", ttl, command)
    if not owner:
        p.error("set AGENT_ID")
    if len(a.resource) > 1:
        p.error("only run takes several resources")
    resource = a.resource[0]
    if a.action == "claim":
        ok, info = take(resource, owner, ttl)
        if not ok:
            print(f"refused: held by {info}", file=sys.stderr)
        return 0 if ok else 1
    if a.action == "check":
        return 0 if held_by(current(resource)[1], owner) else 1
    return 0 if release(resource, owner) else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Error as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(2)
