-- Read-only route screening. Each pose locates the CENTER of a clearance box.
-- Keep a small deliberate gap to the intended road surface.
return function(poses: {CFrame}, size: Vector3, options)
    assert(#poses >= 2, "Provide at least two route poses")
    assert(size.X > 0 and size.Y > 0 and size.Z > 0, "Expected positive size")
    options = options or {}
    local stride = options.spacing or math.min(size.X, size.Z) * 0.5
    local angle = options.turnDegrees or 5
    assert(stride > 0 and stride <= 512 and angle > 0 and angle <= 90, "Invalid sampling")
    local casts, bounds = RaycastParams.new(), OverlapParams.new()
    for _, params in ipairs({casts, bounds}) do
        params.FilterType = Enum.RaycastFilterType.Exclude
        params.FilterDescendantsInstances = options.ignore or {}
        params.RespectCanCollide = true
        params.CollisionGroup = options.group or "Default"
    end
    casts.IgnoreWater = true
    local events, count = {}, 0
    local function note(mode, object, segment, fraction)
        local bucket = events[object]
        if not bucket then
            bucket = {part = object, firstSegment = segment, firstFraction = fraction}
            events[object] = bucket
        end
        bucket[mode] = true
    end
    local function inspect(pose, segment, t)
        count += 1
        for _, object in ipairs(workspace:GetPartBoundsInBox(pose, size, bounds)) do
            note("possibleOverlap", object, segment, t)
        end
    end
    inspect(poses[1], 1, 0)
    for i = 1, #poses - 1 do
        local a, b = poses[i], poses[i+1]
        local length = (a.Position - b.Position).Magnitude
        local _, rotation = a:ToObjectSpace(b):ToAxisAngle()
        local steps = math.max(1, math.ceil(length / stride), math.ceil(math.deg(rotation) / angle))
        assert(count + steps <= 20000, "Split the route into smaller checks")
        for index = 1, steps do
            local from = a:Lerp(b, (index-1)/steps)
            local to = a:Lerp(b, index/steps)
            local delta = to.Position - from.Position
            if delta.Magnitude > 1e-5 then
                local hit = workspace:Blockcast(from, size, delta, casts)
                if hit then
                    note("sweepHit", hit.Instance, i, (index-1+hit.Distance/delta.Magnitude)/steps)
                end
            end
            inspect(to, i, index/steps)
        end
    end
    local findings = {}
    for _, record in pairs(events) do table.insert(findings, record) end
    table.sort(findings, function(a,b)
        if a.firstSegment ~= b.firstSegment then return a.firstSegment < b.firstSegment end
        if a.firstFraction ~= b.firstFraction then return a.firstFraction < b.firstFraction end
        return a.part:GetFullName() < b.part:GetFullName()
    end)
    return {samples = count, findings = findings}
end
