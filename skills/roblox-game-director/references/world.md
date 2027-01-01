# World and camera

## Block out a route with numbers

Use the project's avatar bounds, camera offset, field of view, movement speed and vehicle footprint. If absent, mark working assumptions. Walk the graybox in both directions before decorating. Put a return cue at the confusing junction, not at the entrance the player already found.

- **Arrival.** Verify a supported spawn and an unobstructed first camera. The player's next action should be visible or inferable from motion, a silhouette or a path. Move the spawn, camera bearing or focal object if the player first sees a blank wall.
- **Approach.** For speed `v` in studs/s and readable lead distance `d`, the decision window is `d / v` seconds. At 90 studs/s a warning visible for 45 studs gives 0.5 seconds. If the approach needs 1.5 seconds of warning, expose the cue at least 135 studs ahead. Measure braking separately in the actual vehicle.
- **Clearance.** Sweep the full avatar or vehicle envelope along straights, inner corners, ramps and seams. Centerline rays miss side intrusions. Try diagonal jumps and reverse movement. Account for the chase camera behind the vehicle and the camera boom around the avatar.
- **Long views.** Draw a fan of rays from each usable eye or scope position to the head, center and sides of near and far targets. For moving targets, sample their start, middle and end. Stagger elevations and lateral crossings. Let foliage frame the view. Compare actual screenshots for visual occlusion by parts ignored by queries.
- **Crowds.** Reserve bypass space for idle players, pets and queues. From the outermost station, check that another player's plot cannot fill the only usable viewing cone.

For a read-only geometric sample in Studio, use [the sightline helper](sightlines.luau). Load its returned function in a temporary command or test context. Pass eye positions, world-space sample points, the target's root instance if applicable, and a list of objects to ignore such as the viewing avatar. A hit inside that root counts as visible. For a point without a target, pass nil. The helper never alters the place. It respects queryable geometry, so compare the result with the player camera. A ray is not a swept volume.

## Build visual identity at three distances

From far away lead with silhouettes and value contrast. At approach distance make construction legible through supports, seams, openings and materials. Up close add use marks where the action actually occurs. For example, a ferry landing might have a split loading ramp, contrasting hinge housings and scuffs only along wheel paths.

Use deliberate repeatable modules for rails, windows and stalls. Reserve unique shapes for navigation. Vary by cause such as exposure, occupancy or wear. Avoid identical random rotations across a whole scene. Align trims at joints, bury or support posts, remove coplanar faces and fix leaking undersides. Check transparent overlaps from the reverse angle.

## Hand over editable work

Group by functional area with meaningful names. Give moving parts useful pivots and use consistent placement anchors for future spawns, paths or sockets. Keep navigation surfaces continuous. Inspect collisions independently from visual detail. Explain any intentionally blocked edges. Preserve hand-built edits during regeneration. Save the actual scene and verify that important geometry remains after play stops.
