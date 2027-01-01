# Screen study

For a disputed HUD placement, compare layouts with the same scene, content and camera. The optional offline checker requires Python 3.10+ and the skill folder. Run from that folder. The Studio text can use the method manually.

`python scripts/screen_study.py assets/marsh.json --html study.html`

Create a working copy of the [example](../assets/marsh.json) outside the installed skill. Use [the checker](../scripts/screen_study.py) with that copy. Open the HTML locally. Each line of console output is a JSON result for one view and variant. Use `--strict` on a candidate for exit 1 on any warning. Invalid inputs exit 2. The example intentionally includes a failing comparison.

## Project fields

- Set title, minTouch in pixels and minContrast as a ratio. Use the project's own thresholds. The example values are hypothetical.
- Each view has a unique name, state, size [width,height], insets [left,top,right,bottom] in pixels and reserve, a dictionary of named [x,y,width,height] rectangles normalized against the entire viewport. Use separate views for materially different moments. Measure platform insets once. Avoid applying them to a screenshot already cropped to safe bounds.
- Each named variant lists controls with unique id, solid fill and ink in #RRGGBB and place [ax,ay,dx,dy,width,height]. Anchor fractions use the same point on the control and safe area. Offsets and sizes are pixels. Horizontal position is left + ax × (safeWidth − width) + dx. Vertical is analogous. Optional narrow is [breakpoint,ax,ay,dx,dy,width,height] and replaces placement below that safe width.
- Set touch to true for touch controls. Optional states lists the views' state names in which a control appears. Omit states for persistent items. Use one rectangle for an intentional composite control.

## Interpret results

The checker flags positive intersections between simultaneous controls, incursions into reserved regions, clipping, small touch rectangles and low ink-to-fill contrast using relative luminance. Keep labels short in this schematic. It cannot measure rendered type, rotation, opacity, scene contrast, Z order, focus or touch dispatch. Sample the subject's path at multiple times or reserve its swept bounds. Do not add the areas of overlapping reservations.

The example compares a centered action with an edge control. Its simulated phone insets and movement zones are illustrative. Replace them with project measurements before making a production claim. Test the chosen candidate again during motion in [the running interface](interface.md).
