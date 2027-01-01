-- Intersections of active intervals minus a union of blocked intervals.
-- Times use one clock, half-open ranges [start, finish), in seconds.
return function(required, blocked, response)
    assert(#required > 0 and response >= 0 and response < math.huge, "Invalid window")
    local function valid(x)
        assert(x[1] > -math.huge and x[2] < math.huge and x[1] < x[2], "Bad interval")
    end
    local lo,hi = -math.huge,math.huge
    for _,v in ipairs(required) do
        valid(v)
        lo,hi = math.max(lo,v[1]),math.min(hi,v[2])
    end
    local cuts = {}
    for _,v in ipairs(blocked) do valid(v) table.insert(cuts,{v[1],v[2]}) end
    table.sort(cuts,function(a,b) return a[1] < b[1] end)
    local spans, total, longest, first = {},0,0,nil
    local function add(a,b)
        if b <= a then return end
        local duration = b-a
        total += duration
        longest = math.max(longest,duration)
        table.insert(spans,{a,b})
        if not first and duration + 1e-9 >= response then first = a end
    end
    for _, v in ipairs(cuts) do
        if lo >= hi then break end
        add(lo,math.min(hi,v[1]))
        lo = math.max(lo,v[2])
    end
    add(lo,hi)
    return {spans = spans,total = total,longest = longest,firstStart = first,
        feasible = first ~= nil}
end
