# Route and arena design

Choose a geometry test that matches how the game is played. Keep any new tests in a temporary copy or an isolated test environment.

## Racing and vehicle spaces

Trace the line a driver can actually take. Mark where a silhouette first warns of the corner, where braking must start, where the inside edge clips a vehicle and where the exit becomes visible. Derive the decision window from actual speed. With a measured braking distance, the needed lead can be estimated as speed × response time + braking distance + margin. Do not count a braking interval twice.

Use the longest intended vehicle and a rear camera. Sample the center and both near-edge paths. For a drivable half-width of 30 studs, vehicle half-width of 7 and a 1-stud margin, test offsets near ±22. Use local right vectors so the offsets follow curves. Check the inside rear wheel and outside nose separately for articulated vehicles. Retest at racing speed, including a simultaneous pass if overtaking matters.

A shortcut must change a decision. A narrow fish-market lane can save distance at the cost of a blind exit. Give the merge a visible warning from both paths. Map-only work can provide ordered gate transforms and a clean start footprint without implementing a lap controller.

## Long-range viewing and moving targets

Plan by angles from the real eye position. Estimate each row's elevation angle with `atan2(target height minus eye height, horizontal distance)`. If far silhouettes stack behind near ones, change the terrace, stagger paths laterally or create distinct crossing windows. Verify that a scope, a low eye and both end stations still work.

For every station, inspect a central target and the extreme edges at a near, middle and distant route. Compare clear rays with framed points. A visible but off-screen target needs a camera or composition change. A framed but obstructed point needs a sightline change. A tiny clear silhouette may need a quieter background, larger readable shape or different route timing. Leave space for adjacent players.

## Obby and movement challenges

Measure the reachable landing envelope in the actual controller, including a short run-up and touch input. Calibrate a safe demonstration, a normal challenge and an optional mastery line. Introduce one new movement idea at a time. Vary timing or approach angle before increasing every gap. Teach via a preview from a stable resting surface.

A checkpoint restores footing and a useful camera direction. Test overshoot, landing on the corner, respawn while the platform moves and a player waiting behind. Never treat a static part gap as proof of reachability.

## Combat, social spaces and shared paths

For competitive maps, compare time to first cover, objective access, exposed crossfire and safe exits from each side. Use matched routes and player speeds. A small geometric difference can become an advantage when one team sees the other before cover. Keep recovery away from the dominant sightline. Give high ground a visible approach or counter-route.

For social hubs, draw a fast path through the space and slower loops for groups. Place a queue away from the spawn funnel. Test with an occupied counter and large permitted avatar accessories. A visitor should join or leave without pushing through the audience.

## Check the seams

Test at zone boundaries, where navigation, streaming, music, prompts or checkpoint ownership may change. Travel in both directions, pause at the boundary and retry after respawn. If the brief is map-only, leave persistent clean geometry and clearly named placement anchors. Describe any systems that remain external.
