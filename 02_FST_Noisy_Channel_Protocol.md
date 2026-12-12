# Mission 02 · FST and Noisy Channel Protocol

AURA Subsystem 02 simulates a fictional navigation dialogue at the Sirius Binary System waypoint. The Mealy-style controller uses state, input, and slot memory to compute a transition and reply. Slot memory makes the implementation an extended state machine. The channel adds noise after the controller selects its reply.

| Current state | Input or condition | Next state and behavior |
| --- | --- | --- |
| INIT | A standalone wake or system keyword | GREETING. Greet and ask for the destination. |
| INIT | Other input | INIT. Ask for the wake word. |
| GREETING or COLLECT_SLOTS | Navigation input | Extract available values. Enter CONFIRMATION when all three slots are filled. Otherwise remain in COLLECT_SLOTS and name the missing fields. |
| CONFIRMATION | Yes, optionally followed by a period or exclamation mark | TERMINAL. Confirm the simulated jump. |
| CONFIRMATION | Input beginning with the word no | COLLECT_SLOTS. Clear all three slots. |
| CONFIRMATION | Other input | CONFIRMATION. Ask for yes or no. |
| TERMINAL | Any input | TERMINAL. Report that the session has ended. |
| Unrecognized internal state | Any input | Clear memory and return to INIT with a fallback message. |

The three slots are destination, speed, and clearance code. Destination accepts ASCII letters and spaces after `destination`, `to`, or `for` and stops before a recognized follow-on slot indicator. Speed accepts unsigned ASCII digits after `warp` or `speed`. Clearance accepts ASCII letters and digits after `code` or `clearance` and normalizes to uppercase. Underscores join multiword destinations in confirmation readouts to preserve the word limit.

Each controller reply reserves one of seven whitespace-delimited tokens for simulated noise. The channel samples uniformly from Banana, Labyrinth, Quantum, Midnight, Velocity, Green, and Cosmological. A marker such as `[NOISE:Quantum]` identifies the sampled token. The channel alters the displayed text only. The command-line transcript starts with a disclosure outside the simulated replies and uses a fixed seed by default.

Shannon's channel capacity motivates the exercise. The seven-token cap and inserted vocabulary item are simulation rules and do not estimate a physical channel capacity.
