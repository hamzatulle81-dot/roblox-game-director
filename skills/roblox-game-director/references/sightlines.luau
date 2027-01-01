-- Read-only geometric samples. Run with the intended place loaded.
-- Use the shooter's character as an exclusion, never the target.
return function(eyes: {Vector3}, samples: {Vector3}, target: Instance?, ignore: {Instance}?)
    assert(#eyes > 0 and #samples > 0, "Provide eyes and samples")
    local params = RaycastParams.new()
    params.FilterType = Enum.RaycastFilterType.Exclude
    params.FilterDescendantsInstances = ignore or {}

    local results = {}
    for eyeIndex, origin in ipairs(eyes) do
        for pointIndex, point in ipairs(samples) do
            local direction = point - origin
            assert(direction.Magnitude > 0, "An eye coincides with a sample")
            local hit = workspace:Raycast(origin, direction, params)
            local part = if hit then hit.Instance else nil
            local clear = part == nil or part == target
                or (target ~= nil and part ~= nil and part:IsDescendantOf(target))
            table.insert(results, {
                eye = eyeIndex,
                sample = pointIndex,
                clear = clear,
                firstHit = if part then part:GetFullName() else nil,
                distance = if hit then hit.Distance else direction.Magnitude,
            })
        end
    end
    return results
end
