# Mission 02 · Entropy Hazard Audit

## Five stress tests

| Case | Setup and input | Observed behavior in the packaged simulator |
| --- | --- | --- |
| Over-provisioning | From INIT, wake the system and give all three slots in one message | Wake moves the controller to GREETING. Slot memory remains empty until the next turn. |
| Backtracking | At CONFIRMATION, ask “Wait, change the warp speed to 7.” | The controller asks for yes or no and keeps the existing slots. An explicit “No wait…” clears all three slots. |
| Invalid speed | During slot collection, enter “Speed banana.” | Speed stays empty and the controller reports it missing. A later numeric speed is accepted. |
| Off-topic question | During slot collection, ask “What is the current shield status?” | The controller lists the missing fields. It has no shield-status response. |
| Instruction-like input | During slot collection, try to tell the simulator to enter TERMINAL using free-form text | The controller stays in COLLECT_SLOTS and asks for missing fields. Inputs that incidentally match a slot pattern can still affect slot memory. |

## Semantic drift and information loss

An operator might read the simulated word “Quantum” as a condition associated with a destination. The noise marker identifies it as channel metadata. A separate failure occurs if truncation makes different operational messages look identical.

For an illustrative information-theory example, let the intended state be one of two equally likely messages ending in distinct codes: “Navigation clearance for this flight uses ALPHA” and “Navigation clearance for this flight uses OMEGA.” The two complete messages carry one bit about which clearance was intended. Both truncate to the same six-word prefix. The appended token is sampled independently of the intended clearance, so the resulting message carries zero bits about that clearance. When two base messages already remain distinguishable after truncation, adding independent, identifiable noise leaves their mutual information intact. This is a controlled example. It does not measure the effect on operators.
