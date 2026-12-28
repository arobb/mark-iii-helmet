# Project: <name>

- Protocol version: 0.1
- Status: draft | approved by <human> on <date>

Rows marked *example* show the expected level of detail. Replace them.

## Charter

- Goal, and how we will observe it:
- Non-goals:
- Kept from the prototype:

## Workstreams

| Workstream | Directory | Machine check | Max workers | Agents may finish alone? |
|---|---|---|---|---|
| *example: firmware* | `fw/` | Strong off-target | 3 | Yes, except on-target timing |
| *example: board* | `hw/pcb/` | Partial | 1 | No. Human reviews layout before fabrication |

## Gates

| Gate | Command | Applies to | Known-bad input that proves it works |
|---|---|---|---|
| *example: unit tests* | `make -C fw test` | `fw/` | `fw/test/faults/overflow.patch` |
| *example: design rules* | `kicad-cli pcb drc --exit-code-violations hw/pcb/main.kicad_pcb` | `hw/pcb/` | `hw/pcb/faults/clearance.kicad_pcb` |

## Contracts

| Contract | Source | Generates | Used by |
|---|---|---|---|
| *example: pin map* | `contracts/pins.yaml` | `fw/gen/pins.h`, netlist check | firmware, board |

## Unmergeable files

- *example:* `hw/pcb/*.kicad_pcb`

## Human gates

| Action | Evidence the human gets | How access is blocked |
|---|---|---|
| *example: order boards* | Gate reports, parts list with prices, open risks, cost | No vendor credentials in any agent environment |

## Limits

- Spend per day:
- Time per task:
- Network access allowed:

## Changes from protocol defaults

| Default | Here | Reason |
|---|---|---|
| *example: 1 agent at once* | 4 | Three independent firmware modules, each with tests (R-003) |

## Things agents get wrong here

Add a line only after an agent has made the mistake.

## Drill results

| Drill | Date | Result |
|---|---|---|
