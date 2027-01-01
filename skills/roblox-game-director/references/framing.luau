-- Perspective camera only. The vertical FOV is in degrees.
-- Rectangles use viewport pixels, measured from the upper-left.
return function(camera: CFrame, verticalFov: number, viewport: Vector2, points: {Vector3}, safe)
    assert(viewport.X > 0 and viewport.Y > 0, "Empty viewport")
    assert(verticalFov > 0 and verticalFov < 180 and #points > 0, "Invalid FOV or samples")
    local lo = if safe then safe.Min else Vector2.zero
    local hi = if safe then safe.Max else viewport
    assert(lo.X >= 0 and lo.Y >= 0 and hi.X <= viewport.X and hi.Y <= viewport.Y
        and lo.X < hi.X and lo.Y < hi.Y, "Invalid safe area")
    local focal = viewport.Y / (2 * math.tan(math.rad(verticalFov) / 2))
    local records, visible = {}, 0
    for i, point in ipairs(points) do
        local p = camera:PointToObjectSpace(point)
        local depth = -p.Z
        local row = {index = i, depth = depth, inside = false}
        if depth > 1e-5 then
            local pixel = viewport * 0.5 + Vector2.new(p.X,-p.Y) * (focal / depth)
            row.pixel = pixel
            row.margin = math.min(pixel.X-lo.X, pixel.Y-lo.Y, hi.X-pixel.X, hi.Y-pixel.Y)
            row.inside = row.margin >= 0
            if row.inside then visible += 1 end
        end
        records[i] = row
    end
    return {inside = visible, samples = records}
end
