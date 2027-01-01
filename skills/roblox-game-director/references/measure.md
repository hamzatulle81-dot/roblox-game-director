# Measurement tools

Use the smallest probe that can falsify an assumption. Each file returns a Luau function and does nothing on its own. Load the selected source as a temporary ModuleScript in an isolated local place or wrap the source in an immediately invoked function through an available Studio tool. The examples assume a DirectorTools folder in ServerStorage. Import the optional local DirectorTools.rbxmx into ServerStorage or create the folder and the four named ModuleScripts from the linked sources. Substitute actual dimensions. Do not leave the modules or dummy geometry in a delivered experience.

| Symptom | Probe | What it can establish |
| --- | --- | --- |
| “The target is hidden” | [Sightlines](sightlines.luau) | First queryable hit along each sample ray |
| “The car clips a corner” | [Clearance](clearance.luau) | A swept hit or a possible overlap near a route pose |
| “Mobile cuts off the objective” | [Framing](framing.luau) | Perspective projection and margins in viewport pixels |
| “The next purchase takes forever” | [Progression](progression.luau) | Wait, carry, payback and blocked fixed-income steps |

## Visibility versus projection

```luau
local store = game:GetService("ServerStorage").DirectorTools
local sightlines = require(store.Sightlines)
local framing = require(store.Framing)
local eye = Vector3.new(0, 24, 7)
local aim = Vector3.new(0, 12, -113)
local samples = {Vector3.new(-49, 3, -60), Vector3.new(0, 49, -332)}
local rays = sightlines({eye}, samples, nil, {})
local screen = framing(CFrame.lookAt(eye, aim), 70, Vector2.new(1600, 900),
    samples, Rect.new(72, 48, 1528, 852))
return {rays = rays, screen = screen}
```

For a real actor pass that actor's root as the third sightlines argument. Sample the silhouette, not just a pivot that might sit underground. Pass the viewing character in the exclusion list. Check one actor root per call when different actors may occlude one another. The default query respects the default collision group and queryability. Transparent queryable objects can block a ray. Non-queryable visual geometry may be missed.

Use the actual vertical perspective FOV and a matching camera frame. The safe rectangle uses the same pixel coordinates as the viewport, with origin at the upper left. Omit it for the full viewport. Behind-camera points have no pixel. A negative margin marks a projected point outside the requested region. Do not use this estimate for orthographic views, lens distortion or near-plane clipping. Inspect real device captures for occlusion by interface elements.

## Route screening

```luau
local check = require(game:GetService("ServerStorage").DirectorTools.Clearance)
local centers = {CFrame.new(0, 3.6, 0), CFrame.new(0, 3.6, -40)}
local tracks = {}
for _, offset in ipairs({-22, 0, 22}) do
    local poses = {}
    for _, cf in ipairs(centers) do table.insert(poses, cf * CFrame.new(offset, 0, 0)) end
    tracks[tostring(offset)] = check(poses, Vector3.new(14, 6, 14),
        {spacing = 6, turnDegrees = 5, group = "Default", ignore = {}})
end
return tracks
```

Provide ordered center transforms aligned to the path. Include the first pose again at the end of a closed loop. Use the real collision group. Exclude the test vehicle and its occupants for a static geometry pass. In Play, an avatar standing at the example origin can register as an initial overlap. Do not exclude the whole map. Keep tires and intended road contact outside this body box. A wrong center height can turn the road into a false obstacle. Runs are limited to 20,000 sampled poses per call. Split long courses with a shared boundary pose.

Read `firstSegment` and `firstFraction` as an approximate search location. `possibleOverlap` uses bounding boxes and can over-report complex meshes. `sweepHit` indicates a translated box contacted geometry. Rotation is subdivided, not continuously swept. Static overlap with terrain and very fast moving obstacles can be missed. This check cannot establish ground support, braking, driveability or complete collision freedom. Inspect each suspicious pose, then try the route in Play.

## Economy screening

```luau
local simulate = require(game:GetService("ServerStorage").DirectorTools.Progression)
return simulate({balance = 1, income = 4, upkeep = 1},
    {{cost = 11, addIncome = 2}, {cost = 12}})
```

Use dense arrays and nonnegative integer units. The model buys immediately when affordable, including at tick zero. It retains spare currency and applies new rates to the following tick. A blocked step returns `blockedAt` and `deficit`. Supply an alternative chain as a separate run. Purchases are sequential. Active play, caps, random rewards, daily grants, refunds, other players, and real elapsed time are outside the model. Never execute purchases or change balances to test this helper.
