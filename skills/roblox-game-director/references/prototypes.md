# Spatial prototypes before final art

## Draw the playable graph

Name actual decisions as nodes. Examples include a dispatch point, exposed bend, shortcut landing, recovery bay and finish. Use directed edges, because a drop, locked door or one-way conveyor may prevent the reverse trip. Separate measured travel times from estimates. Walking, driving and waiting costs must use the same unit.

Make a graph for each state that changes connectivity, such as before and after a gate opens. Include a legitimate reset edge only when it really returns the player and keeps required progress. A room can be reachable yet unable to reach the objective. Check the [route graph recipe](lab.md) from each intended starting side.

**Example.** A six-second lift competes with a 12-second stair route. A player who misses the lift waits ten seconds. Test both arrivals. If only one branch is ever competitive, change the preview or timing so the decision is legible. For a peaceful exploration game a slow scenic route can be an intentional choice.

## Prototype the hardest seam

- Vehicle road — mark front and rear tire contact paths. Sweep the body separately, especially at a crest, bank transition and merge. For a curve with center radius R and offset x, the inner path is tighter by x. If x approaches R, inspect for self-intersection. A collider spanning the road can make the center feel fine while a rear tire falls through a gap.
- Platforming — measure takeoff and landing from the permitted range of approach angles. A reach envelope sampled only from maximum speed fails players who have just respawned. Test a late jump, an undershoot and a camera reversal.
- Wildlife terrace — aim from each end rather than duplicating the center view. Measure eye heights, silhouette extent, lateral speed and the overlap of open view with available action time. Allow separate targets to be visible at different instants.
- Shared lift — compare both landing heights to the deck, then walk across with a second avatar blocking the preferred side. Update path availability when the lift is absent.
- Social plaza — run a through-route and a gathering loop at once. Furniture should shape conversation while leaving a path around the occupied area.

## Distinguish three questions

Does the graph contain a legal route? Can the character physically travel it? Does the player perceive the route early enough? Use route analysis for the first, clearance and ground checks for the second, camera and timing evidence for the third. A single success cannot answer all three.

## Handoff for a map-only build

Keep region names meaningful. Identify intended path direction, reusable pivots, collision surfaces and attachment locations. Prefer an existing project convention over introducing a new hierarchy. Close the exterior view and cover openings visible from unintended angles. Save a clean arrival view. Remove measurement props, dummy triggers and duplicate spawn points from the deliverable.
