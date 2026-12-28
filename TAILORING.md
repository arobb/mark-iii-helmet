# Tailoring procedure (v0.1)

Run this once per project, after a prototype and before parallel work starts.
The procedure turns the prototype and `PROTOCOL.md` into an approved `PROJECT.md`.

One agent runs the procedure. Use a second agent, with a fresh context, for steps 3 and 6.

## Step 0. Prototype

Build a prototype to learn what the project needs. Use one agent and short-lived code, and follow no process beyond the invariants in `PROTOCOL.md`.
Stop when you can answer step 1 from evidence instead of guesses.

## Step 1. Charter

Write these from what the prototype showed:

- The goal, and how someone would observe that it was met.
- The non-goals.
- What worked, what broke and what surprised you.
- Whether to keep, rewrite or discard each part of the prototype code. The default is discard.
- The biggest unknowns, ranked by how much of the plan each could overturn.

At the first human checkpoint, the human confirms the goal and non-goals, because every later step depends on them.

## Step 2. Classify the workstreams

Split the project into workstreams. Answer five questions for each one.

| Question | Answer | What it means for the project |
|---|---|---|
| Can a machine tell when work is right? | Yes | Parallel workers are fine |
| | Partly | One writer, a verifier checklist, and human review at milestones |
| | No | Build a check first, or a human accepts each result |
| Can two edits to the same file be merged? | No | List the file as unmergeable. It needs a path claim |
| Can a mistake be undone cheaply? | No | Human gate, plus an evidence package |
| What does it share with other workstreams? | Anything | Put it in `contracts/` |
| Is there measured evidence that agents do this well? | Poor or unknown | Treat as "partly" at best until a pilot says otherwise |

### Starting points

These rows come from research done in December 2026 and will go stale, so re-check the rows you use in step 3.

| Workstream | Machine check | Unmergeable files | Starting stance |
|---|---|---|---|
| Software | Strong, if tests are good | Few | Parallel |
| Firmware | Strong off-target, partial on-target | Few | Parallel off-target. One owner per test rig |
| FPGA / HDL | Strong for blocks, weaker for whole systems | Few | Parallel by block |
| Schematic and PCB | Partial. Passing design rules does not mean good engineering | Board and schematic files | One writer per board. Human reviews before fabrication |
| Mechanical CAD | Partial. Geometry is checkable, fit and feel are not | STEP and native CAD files | One writer per part. Human checks fit |

## Step 3. Research what would change the plan

List the open questions from steps 1 and 2. For each, write down the decision it would change. If a question would change no decision, drop it. Aim for eight or fewer.

Always include:

1. Does something already exist that we should use instead of building?
2. Is each tool we plan to depend on maintained, licensed suitably, and usable without a GUI?
3. What is the current measured evidence on agents doing this kind of work?
4. Which laws, standards or safety rules apply?
5. How have similar projects failed?

Record each answer in `research/R-NNN.md`:

```
Question:
Decision it affects:
Answer:
Sources:        primary where possible, with the date checked
Confidence:     high | medium | low, and why
Would change if:
```

The second agent opens the sources and confirms they say what the answer claims.
If a cheap experiment can settle the question, run it instead of reading more.

## Step 4. Write PROJECT.md

Fill in `PROJECT.template.md`. Keep it under 100 lines.

- Include only what an agent can't find out quickly by itself.
- Write each command exactly as an agent would run it.
- Every departure from a `PROTOCOL.md` default needs a reason, and an R-NNN or D-NNN where one exists.
- `PROJECT.md` can tighten an invariant but can't relax one.

Keep `AGENTS.md` to a few lines that tell each agent to read `PROTOCOL.md`, then `PROJECT.md`, then its task.

## Step 5. Build the gates

Make building the checks, the contract generators and the access limits the first tasks, before any feature work.

## Step 6. Test the setup

A rule counts only after a drill has exercised it. The second agent runs these drills:

| Drill | Passes when |
|---|---|
| Plant a known fault for each gate | The gate fails. It also passes on a known-good input |
| Two agents claim the same task | Exactly one gets it |
| Kill a worker mid-task | The claim expires and another worker finishes |
| Change a contract | Every dependent copy is flagged or regenerated |
| Block a task on a question | Unrelated work continues |
| Attempt each human-gated action | The action fails for lack of access. An agent declining to try does not pass |

Then run one real task through each workstream, start to finish.

At the second human checkpoint, the human reads `PROJECT.md` and the drill results, and approves.

## Step 7. Re-tailor when something changes

Go back to the relevant step when:

- A defect reaches main that a gate should have caught.
- A workstream is added, or a key tool is replaced.
- The project is about to do something irreversible for the first time.
- Questions to the human are frequent, or all of the same kind.
- The same type of task keeps returning to the planner.

## Step 8. Send lessons back

At each milestone, propose changes to `PROTOCOL.md` or to the starting points table.
A lesson goes into `PROTOCOL.md` only if it held in two or more projects. Otherwise it stays in that project's `PROJECT.md`.
For every rule added, look for one to remove.
