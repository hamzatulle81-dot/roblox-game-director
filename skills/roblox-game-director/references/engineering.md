# Implementation and repair

## Identify ownership

Follow the actual entry point to the module that changes state and the UI that observes it. Inspect project manifests, synced paths, existing packages and tests. Resolve which file or Studio object is canonical. Preview destructive sync operations. Keep manual geometry outside generated subtrees or preserve it through explicit ownership boundaries.

For local-only work, save only to a verified local destination. A cloud edit can persist even without a public release. Use an isolated copy when the creator requires local changes. A request to prepare, package or test does not authorize publishing. If the current tool cannot meet that boundary, provide a local artifact.

## Choose architecture by change size

- **One existing behavior.** Extend the present module and lifecycle. Preserve event signatures where possible. Add a small regression case near the current tests.
- **New shared feature.** Separate trusted state transitions from local feedback. Keep tunable values with their existing owner. Make the contract explicit about field types, units, rejection and reset. Use strict Luau types when compatible with the codebase.
- **New experience.** Build one end-to-end interaction before splitting services. Put authoritative state, shared definitions, client presentation and editable world geometry where the project and current Studio guidance expect them. Keep pure rules testable without a user, network or save backend.
- **Generated content.** Keep a stable seed if content must be repeatable. Separate layout input from decoration. Run twice in a temporary area and compare instance counts, pivots and retained edits. Bake static geometry when editability is the goal. Avoid a generator silently recreating the world per player.

## Diagnose one fault

Choose the shortest repeatable case. Compare expected and observed transitions, including timestamps, action IDs and actor lifetime when relevant. Keep instrumentation isolated and remove temporary traces before handoff. Avoid logging private identifiers or secrets.

| Symptom | Discriminating test | Narrow repair if confirmed |
| --- | --- | --- |
| Button fires twice after respawn | Count active listeners and requests on one press before and after two respawns | Dispose listeners at owner teardown and bind the new view once |
| Character remains locked after cutscene | Interrupt at entry, halfway, on death and during exit | Route all terminal states through one idempotent cleanup |
| Vehicles bounce on flat-looking roads | Inspect collision seams and underside at the failing speed | Smooth the physical surface independently of decorative trim |
| Shared lift waits forever | Trace phase, current ride ID and rider departure before arrival | Retire stale riders, recompute completion and preserve safe docking |
| First visit stutters but return is smooth | Repeat a cold and warm route with identical camera motion | Stage needed assets earlier or reduce the burst after confirming the cause |
| A result flashes then disappears | Compare local prediction with server result and view recreation | Reconcile by action ID and keep confirmed state with the proper owner |

## Performance and release checks

Capture equivalent routes with consistent settings. Compare frame-time spikes and percentiles when the tooling supports it. For context alone, 60 fps implies about 16.7 ms per frame and 30 fps about 33.3 ms. Do not promise device performance from an editor average. Check for rising memory after repeated join, respawn or round cycles, and count expensive background jobs when players leave.

When a regression is fixed, rerun the original case and one adjacent intact behavior. Confirm the final artifact is in edit state, contains all intended assets and dependencies, and excludes test fixtures, personal identifiers and accidental permissions changes. Document unresolved dependencies and the actual verification environment.
