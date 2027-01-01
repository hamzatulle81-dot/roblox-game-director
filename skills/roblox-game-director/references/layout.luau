-- Axis-aligned viewport rectangles in pixels. Pass only concurrent visible elements.
-- Entries use {id = string, box = Rect, touch = boolean?, layer = string?}.
return function(safe: Rect, entries, minTouch: Vector2)
    assert(safe.Width > 0 and safe.Height > 0 and minTouch.X >= 0 and minTouch.Y >= 0,
        "Invalid bounds")
    local seen, clipped, small, overlap = {}, {}, {}, {}
    for i, e in ipairs(entries) do
        local a = e.box
        assert(type(e.id) == "string" and e.id ~= "" and not seen[e.id], "Invalid ID")
        seen[e.id] = true
        assert(a.Width > 0 and a.Height > 0, "Empty rectangle")
        if a.Min.X < safe.Min.X or a.Min.Y < safe.Min.Y
            or a.Max.X > safe.Max.X or a.Max.Y > safe.Max.Y then table.insert(clipped,e.id) end
        if e.touch and (a.Width < minTouch.X or a.Height < minTouch.Y) then table.insert(small,e.id) end
        for j = 1, i-1 do
            local other = entries[j]
            if not (e.layer and e.layer == other.layer) then
                local b = other.box
                local width = math.min(a.Max.X,b.Max.X) - math.max(a.Min.X,b.Min.X)
                local height = math.min(a.Max.Y,b.Max.Y) - math.max(a.Min.Y,b.Min.Y)
                if width > 0 and height > 0 then
                    table.insert(overlap,{a = other.id,b = e.id,pixels = width*height})
                end
            end
        end
    end
    return {clipped = clipped, small = small, overlap = overlap}
end
