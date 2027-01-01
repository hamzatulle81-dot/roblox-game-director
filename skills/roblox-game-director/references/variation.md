# Authored variety and procedural worlds

## Design the difference before generating

For each area, identify the repeated behavior, the changed decision, a visual promise and one constraint that must remain fair. If the brief is art only, vary weather exposure, construction, age and occupancy without changing collision, visibility-critical props or mechanics. Use fewer strong variants before increasing the number of combinations.

| Stable idea | Early version | Later version | Invariant |
| --- | --- | --- | --- |
| A wildlife crossing | An open, slow broadside view | A brief opening between two reed beds | At least one usable viewing window per intended tier |
| A courier shortcut | A ramp bypasses a queue | The bypass has a sharp entry for long cargo | At least one legal route for the largest load |
| A partner-operated gate | Both partners see the gate | One partner sees its silhouette through a window | Partners can communicate and recover after a departure |
| A workshop bench | A repeated bay with clean tools | A repaired bench with mismatched planks and clamps | Work surface height, sockets and controls stay consistent |

## Generate with constraints

1. Preserve the project's seed and ownership conventions. Split decisions into route topology, geometry, interactive sockets, decoration and cosmetic variation. Use independent deterministic random sequences where reproducibility matters. A color edit should not reroll the route.
2. Reserve protected volumes for spawns, moving rigs, openings, camera booms, sightlines and recovery. Validate the main route first, then place optional branches. Choose a legal replacement or a bounded retry if a candidate fails. Provide a known-good fallback for required content.
3. Save a minimal reproduction record for a bad seed. Include generator version, key parameters, failing region and violated condition. Compare the same seed on a second generation. Identify whether ordering, replication timing or mixed random streams explain a difference.
4. Select test seeds for specific risks, such as the tightest turn, densest decoration, smallest plot, longest return and a forced missing piece. Test the fallback explicitly. Passing a sample does not guarantee every layout.
5. If the task calls for editable scenery, bake stable modules into an owned region. Keep authored overrides separate. Rebuild a single region in a copy before widening the operation. Never delete an unrelated child because its display name resembles a generated one.

## Keep repetition intentional

Follow a repeated shape with an exception that matters. Three matching dock roofs make the raised roof of the repair slip a destination. An alternating row with arbitrary colors can make every stall look equally important. Check the skyline, running route and paused camera separately. If an asset kit is incomplete, favor a smaller coherent vocabulary over conspicuous placeholders.
