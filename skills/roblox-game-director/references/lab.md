# Advanced measurements

Use these optional functions in a disposable local test place. Import DirectorTools.rbxmx under ServerStorage or create the named ModuleScripts there from their sources. Each example runs independently in a server command context. Replace sample inputs with measured values. Use dense ordered lists. These examples are demonstrations and contain no live data collection.

## RouteScan and Footing

[RouteScan](routescan.luau) takes up to 1,000 unique string node IDs, directed links in seconds and two endpoints. It reports shortest time, a route, unreachable nodes, reachable nodes without a path to the finish and those without a way back to the start. An intentional one-way finish can be correct. Separate snapshots are needed for timed doors, inventory states or access rules.

[Footing](footing.luau) casts downward from above each world-space contact point using collidable surfaces and the supplied collision group. Gap is positive when the ground is low. Check each wheel or landing corner. Nearby overhead surfaces can yield a false rise. Inspect the hit object, exclude the rig and adjust search height. Water is ignored. A finite sample cannot prove continuous support.

```luau
local t = game:GetService("ServerStorage").DirectorTools
local route = require(t.RouteScan)({"yard","fork","dock","pit"},
    {{"yard","fork",3},{"fork","dock",5},{"fork","pit",2}}, "yard", "dock")
local footing = require(t.Footing)({Vector3.new(4,0,-8),Vector3.new(-4,0,-8)},
    {above=2,below=4,maxGap=.4,maxRise=.3,maxSlope=25,group="Default",ignore={}})
return {route=route, footing=footing}
```

## Layout and Windows

[Layout](layout.luau) checks axis-aligned pixel rectangles for positive overlap, clipping and a project-defined minimum touch size. Convert visible bounds and safe area to the same coordinate space. Intentional nesting can share a layer ID to suppress pairwise overlap for that pair. Omit unrelated hidden states. Rotation, real focus and touch routing need a live check.

[Windows](windows.luau) intersects required intervals and removes the union of blocked intervals. All timestamps are seconds on one timeline. Supply one continuous interval per prerequisite. Run separate checks for multiple opportunities. The final argument is required uninterrupted duration. The function does not model accumulated charge or buffered actions.

```luau
local t = game:GetService("ServerStorage").DirectorTools
local ui = require(t.Layout)(Rect.new(24,8,780,380),{
    {id="focus",box=Rect.new(680,270,750,340),touch=true},
    {id="toast",box=Rect.new(550,280,705,325)}
},Vector2.new(44,44))
local view = require(t.Windows)({{2,5},{2.5,4.8}},{{3.4,4}},1)
return {ui=ui, view=view}
```

## Lifecycle and FrameBudget

[Lifecycle](lifecycle.luau) expects a complete ordered trace for one serialized resource. Each generation has one begin, at most one apply and one end or cancel. An ignored event has no effect. Set the last argument true only when the trace should have closed. It cannot find missing instrumentation, enforce safety or audit arbitrary concurrent workflows.

[FrameBudget](framebudget.luau) accepts positive frame durations and a budget in milliseconds. It uses nearest-rank percentiles and counts frames strictly above the budget. The rate is total frames divided by elapsed seconds. A small example only proves arithmetic. Keep capture order for consecutive spikes.

```luau
local t = game:GetService("ServerStorage").DirectorTools
local ride = require(t.Lifecycle)({
    {id="A",op="begin"},{id="A",op="cancel"},{id="B",op="begin"},
    {id="A",op="ignored"},{id="B",op="apply"},{id="B",op="end"}
},true)
local frames = require(t.FrameBudget)({12,18,26,15,13,12},1000/60)
return {ride=ride,frames=frames}
```
