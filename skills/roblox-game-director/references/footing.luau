-- Ground support under ordered, world-space sole or tire contact positions.
-- Use separate runs for separate wheels. Returns samples, never moves an instance.
return function(points: {Vector3}, policy)
    assert(#points > 0 and #points <= 20000, "Expected 1..20000 contact samples")
    local above, below = policy.above, policy.below
    assert(above > 0 and below > 0 and above+below <= 10000, "Invalid search window")
    assert(policy.maxGap >= 0 and policy.maxGap <= below and policy.maxRise >= 0
        and policy.maxRise <= above, "Tolerance outside search window")
    assert(policy.maxSlope >= 0 and policy.maxSlope <= 90, "Invalid slope")
    local p = RaycastParams.new()
    p.FilterType = Enum.RaycastFilterType.Exclude
    p.FilterDescendantsInstances = policy.ignore or {}
    p.RespectCanCollide = true
    p.CollisionGroup = policy.group or "Default"
    p.IgnoreWater = true
    local rows, failed = {}, 0
    for index, point in ipairs(points) do
        local hit = workspace:Raycast(point + Vector3.yAxis * above,
            -Vector3.yAxis * (above + below), p)
        local row = {index = index, status = "missing"}
        if hit then
            row.part = hit.Instance
            row.gap = point.Y - hit.Position.Y
            row.slope = math.deg(math.acos(math.clamp(hit.Normal.Y, -1, 1)))
            if row.gap > policy.maxGap + 1e-4 then row.status = "drop"
            elseif row.gap < -policy.maxRise - 1e-4 then row.status = "rise"
            elseif row.slope > policy.maxSlope + 1e-4 then row.status = "slope"
            else row.status = "supported" end
        end
        if row.status ~= "supported" then failed += 1 end
        rows[index] = row
    end
    return {samples = rows, failed = failed}
end
