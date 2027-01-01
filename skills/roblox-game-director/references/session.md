# Shared actions and recovery

## Give each consequential action an identity

Define the resource, authoritative phase, current generation, participants, terminal conditions and cleanup owner. Use an identity tied to the action lifetime. A player alone is insufficient because the same player may already have started the next trip. Check both ownership and current state again after asynchronous work.

**Freight lift drill**

| Order | Event | Expected result |
| --- | --- | --- |
| 1 | Ride A begins with two players | A owns the controls and only current participants count |
| 2 | A rider disconnects before docking | Remove that rider from pending work. Keep safe motion constraints |
| 3 | A completes or safely cancels | Release A's ownership once, then confirm a new call works |
| 4 | Ride B begins | B owns the lift independently of A |
| 5 | A delayed completion for A arrives during B | Record the old event as ignored. B's controls, pending riders and destination remain unchanged |
| 6 | B docks | Exactly one completion, correct landing and usable controls |

Repeat at the transition boundary, including two departures and late join. If an action has a safety-critical physical phase, let it settle or reset safely before reopening. Clearing a boolean immediately can let the next caller take ownership of moving geometry.

## Distinguish receipt from side effect

Feed [Lifecycle](lab.md) an ordered record of one serialized resource. Log begin, the single consequential mutation if any, end or cancel, and ignored callbacks. A late message is expected in many systems. Mark a stale write only when an old event actually changes state. Test the trace before and after repair. Partition independent resources. A trace that begins halfway through an action needs the prior state first.

## Recover from uncertain commits

When a durable operation times out, determine whether the original operation committed before applying it again. Use the existing system's stable key and reconciliation path. Preserve pending state in the UI while the outcome is uncertain. If capacity or eligibility changes while waiting, reconcile the same request and avoid crediting an unrelated replacement instance.

## Minimum evidence

Observe authoritative state as well as both players' views if the feature is shared. Include the generation and logical order of the failure, the exact action that became possible again and the behavior of the next session. Keep raw personal identifiers and private telemetry out of the report. If multiple clients are unavailable, report the exact synthetic sequence separately from a live disconnect test.
