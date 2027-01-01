# Actors, animation and encounter design

Start from the behavior the player needs to read. Use existing rigs, animation conventions and permissions. Choose the simplest model of motion that supports the interaction. Do not add autonomous actors to a scenery-only request.

## Wildlife and ambient life

Choose a reason to move, a route and an interruption. A heron stalks the bank, freezes when disturbed and lifts toward a visible perch. A herd queues at a crossing and spreads after leaving it. Different species need different height, posture, cadence, turning space and rest behavior. Recoloring one walk cycle rarely communicates species or rarity.

For a moving target, define the readable side, crossing duration, safe separation and reset point. Keep the head and center readable for a predictable window. Show a cue before entry. Stagger phases so all actors never reverse together by accident. Avoid despawning in plain view. Verify from both outer stations and the narrowest supported camera.

## Encounter states

| Phase | Player-facing information | Failure to test |
| --- | --- | --- |
| Patrol or idle | Route and current attention | Two agents claim one narrow doorway |
| Suspicion | What raised attention and where | Two stimuli arrive in one update |
| Commitment | Telegraph, direction and escape option | Target disappears after windup |
| Active action | Contact, authoritative outcome and safe miss | Delayed response, repeated contact or new character |
| Recovery | When control or vulnerability returns | Interrupt, stun, death or disconnect |
| Reset | Home route and restored state | Return path blocked or area unloaded |

Pick only relevant phases. Define which transitions can interrupt, who owns an action and how stale callbacks are discarded. Track the specific action generation. A timeout from a previous attack must never release a later one. Recompute a blocked path on evidence of failure with a bounded retry and reachable fallback. Avoid a full navigation search every frame.

## Timing and motion

Block anticipation, travel, contact and settle poses in the intended camera. Align planted feet, grips, wheel contact and held props to the body and surface. Set movement speed from stride length and cadence. For a full walk cycle advancing 6 studs, 9 studs/s implies 1.5 cycles/s. Use measured rig motion where possible.

Compare a clean action, interruption and miss. Check head and hand clipping, root drift, abrupt animation priority changes and repeated sound triggers. Verify that touch players can perceive the telegraph and respond. Use input-to-response observations before blaming network delay.

## Cooperative and competitive consequences

Give teammates information and an action that changes the outcome. Test losing a participant during a joint action. Resolve control, pending votes, reservations and shared objects without trapping the survivors. For a shared catch or combat result, follow [the ownership guide](systems.md). Keep client-only decoration separate from the authoritative actor. Never grant rewards from a cosmetic model's position alone.
