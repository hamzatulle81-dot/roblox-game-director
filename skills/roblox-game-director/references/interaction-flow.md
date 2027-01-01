# Design transitions before drawing menus

Choose the moment of commitment. Sketch only states that change what the player sees, can do or risks losing. For each, name the visible cue, valid action, responsible owner, exit and focus destination. Keep an exit available during a failed or interrupted action where the game permits it.

## Field journal example

| State | Primary reading | Action and ownership | Interruption or return |
| --- | --- | --- | --- |
| Exploring | Landmark and available station | Local movement approaches the station | Leaving range removes only its prompt |
| Observing | Subject, usable span, remaining time | Existing focus input owns the gesture | Release restores the previous camera and input |
| Awaiting save | Current thumbnail and pending mark | One request owns the current attempt | Closing the journal cannot erase the request or redispatch it |
| Recorded | Stable entry and short confirmation | Confirmed record updates the matching row once | A newer selection keeps focus |
| No space | Capacity and next safe action | Existing storage owner handles space changes | Return to the same pending subject if still valid |
| Subject gone | Named cause and nearest recovery | Return to the deck | No stale confirm or duplicate reward |

This is a sample for an existing feature. Keep absent mechanics out of a map or visual-only task.

## Touch, controller and keyboard

Reserve the simultaneous movement, camera and action regions in gameplay. On entering a modal, decide what happens to held controls. Test a finger moving across the boundary, a release outside, and switching input while focus is on a disappearing row. Trace a controller path from initial selection to the last enabled action and back. Check that hiding a parent removes its input ownership. Restore the originating selection or the nearest valid neighbor.

For content-heavy UI, design the empty view and the longest populated row first. Keep an item identifier stable when sorting. Preserve scroll position relative to the selected item. Test an item being removed between inspect and confirm. Show a reason and refresh the selection without selecting a different purchase automatically.

## Compare variants using one trace

Replay the same item, attempt and return through the chosen layouts. Match the requested tone, first useful reading, occlusion, interaction cost and recovery. Record what each option sacrifices. If a narrow rail protects the subject but blocks the camera gesture, compare a context label outside the drag area. Keep the design that solves both when available. Verify in the actual input context after geometry passes.
