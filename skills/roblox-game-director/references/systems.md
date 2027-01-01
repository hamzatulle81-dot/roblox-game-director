# Systems and ownership

Read the project's actual entry points and the current Roblox guidance first. Match its conventions and dependencies. Keep a small change local. Introduce a new service or framework only when a real ownership problem justifies it.

## Trace one transaction

Write down the owner, input, precondition, mutation, rejection and cleanup. For shared outcomes, the client expresses intent. The server derives eligibility, cost, distance, timing, ownership and outcome from trusted state. Keep presentation responsive. Bound remote work, validate types and finite numbers, reject stale references, and limit rates by action.

**Example – two players claim the same roaming creature**

1. Resolve the current creature and its generation on the server. A streamed visual or local cursor hit alone is insufficient. Verify the player's state, range, visibility and capacity.
2. Move the claim from available to reserved before any operation that can yield. Use a unique claim key scoped to that creature generation. Handle simultaneous and repeated requests deterministically.
3. Commit once, reconcile the visible result for both players and release or recover a failed reservation. If the commit outcome is uncertain, reconcile the original key before retrying. Avoid rewarding a recycled entity.
4. Test a full inventory, two simultaneous claims, duplicate input, a disconnect during commit and a retry. State which cases were observed.

## Persistence and lifecycle

- Separate session state from durable data. Validate the loaded schema and preserve compatible unknown fields. Never replace a failed read with a fresh save over existing progress. Use isolated test data for migrations and failure drills.
- Give temporary effects, threads, listeners, input contexts and previews an owner. Dispose at the relevant boundary. Re-enter twice and compare counts and visible behavior.
- Handle late join, character replacement, temporarily missing streamed instances and teardown. Do not make a client wait forever for distant optional scenery. Rebind to the current character or streamed object without duplicating listeners.
- Keep test hooks out of public builds. Review external asset scripts and dependencies before use. Do not embed credentials or private data.

## Performance investigation

Record the device or simulator profile, camera, route, player count and scene density. Reproduce the slow interval. Distinguish render load, physics, script time, allocations, traffic and asset arrival. Profile before selecting a fix. Check burst cost as well as the steady state.

For a crowded habitat, compare the same view with distant cosmetics temporarily simplified, then with cosmetic animation throttled. Keep authoritative simulation intact. For a vehicle route, test streaming at the fastest real approach, then return to the start to detect leaked instances. Report measured values with units and conditions. If profiling is unavailable, label the suspected cause and give a repeatable check.
