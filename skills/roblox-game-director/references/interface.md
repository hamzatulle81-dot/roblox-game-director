# Responsive interface and accessibility

## Model real states before adding polish

List the action, primary information and competing controls for each important state. For an inventory over gameplay, consider movement, camera drag, close, inspect, selected item, confirmation and a network rejection. Decide which controls stay active. Avoid an invisible backdrop absorbing input after dismissal.

Place HUD content in player screen space. Reserve world-space labels for information tied to a location. Use short text and distinctive silhouettes. Keep stable numbers aligned. When language changes, give text room before reducing type size. Check the project's actual languages, number formats, player names, large balances and empty states.

## Diagnose a missed tap

1. Reproduce with the same device orientation, insets, zoom and concurrent overlays. Capture rectangles after layout settles. Keep all measurements in a single viewport coordinate system. Compare bounds with the [layout recipe](lab.md).
2. Identify clipping, a sibling overlay, an intentional parent-child intersection or a touch target below the project's chosen size. If overlap is intentional, explicitly decide which element receives input.
3. If geometry is clear, trace activation through the current input context, focus, disabled state and owner. Test one tap, long press, rapid re-open, camera drag across the control and a controller-to-touch switch when supported.
4. Verify the action commits once. Restore focus and camera behavior on cancel, respawn, success and failure. Make a delayed result update the current view only if its request is still relevant.

## Example — a racing result card

Keep the requested neon rail around the border. Place the position and lap time on a stable dark plate. Animate a record stamp outside the digits after the time settles. If the narrow state cannot fit the gap to leader, move the gap to a second line. Preserve the next-race action and its focus order. A large decorative badge is the first candidate to shrink.

## Acceptance conditions

- Critical warnings remain understandable without sound, color or motion alone. Preserve a useful reduced-motion path for camera impulses, rapid flashes and screen-filling effects.
- On controller, reach the last option, back out one level and recover a valid selection. A closed menu must not steal the next action.
- On touch, steer while activating the nearest action. Test a finger obscuring its own target. Verify that no critical reaction cue sits behind a thumb.
- Inspect both default and unusually long content. Check visual order and focus order separately. If only geometry is available, identify which input and readability checks remain unrun.
