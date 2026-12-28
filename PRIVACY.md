# Privacy requirements

The repository is public. These requirements are mandatory for both helmet variants and every repository contribution.

## Data that must stay outside GitHub

- Do not record the child's actual head measurements, calculated fit parameters based on those measurements, or other personal dimensions.
- Do not record the child's name, birth date, contact information, face or head photographs, scans, voice recordings, or any other identifying or sensitive information. Do not record equivalent private data about other wearers.
- Do not publish a personalized model, mesh, drawing, mold, slicer project, G-code, test result, photograph, or other artifact from which personal dimensions or identity could be recovered.
- These rules apply to all commits (including history), branches, tags, Git objects, filenames, metadata, issue and pull request text, comments, workflow logs, artifacts, releases and any other remote repository content. Do not rely on deleting an exposed file afterward.

## Adjustable fit

Design the child helmet with configurable sizing and replaceable padding. Derive actual fit dimensions locally on the owner's device and keep the private parameter file and every personalized output outside the repository and out of the agent's publishing environment. Commit only generic parameters, adjustment mechanisms, clearly labeled synthetic examples and non-identifying test outcomes. Do not use actual measurements to determine committed bounds or default values.

## Mandatory publication gate

Before publishing design or validation artifacts, implement, test and obtain human approval for a fail-closed publication gate. Until then, do not publish feature work. The human-authorized initial protocol and policy import is the only bootstrap exception.

The gate must:

1. Inspect every new commit and its complete outbound changes (including paths, content, metadata, history and binary artifacts), rejecting files that cannot be checked or whose provenance is uncertain.
2. Reject private fit files, personalized generated artifacts, and detected private information. Use only synthetic data to test the rejection paths. Do not put actual private values in source, fixtures, logs or configuration.
3. Require independent privacy review of the proposed public contents before remote publication.
4. Withhold remote-write credentials from any worker or environment that handles actual fit data. Only a designated, restricted publication path may write to the public repository; prevent bypass through direct Git, GitHub APIs, alternative branches and artifact uploads.
5. Stop on an unavailable check, missing review, uncertain result or failed access-control test. Do not bypass the gate to fix the gate.
6. Apply available server-side file restrictions as defense in depth. Local Git hooks, ignore patterns and post-push CI alone are not hard enforcement. Content scanning cannot guarantee detection of every possible personal datum.

Keep the implementation and fault-injection results in the project, without private data. Demonstrate that an unchecked writer cannot publish, that each prohibited test payload is rejected before upload, and that a safe synthetic payload passes. Record the results during tailoring and require the owner to approve the gate before feature publication.

If prohibited data may have been exposed, stop all publication and notify the owner without reproducing the data. Treat the exposed remote content as potentially copied.
