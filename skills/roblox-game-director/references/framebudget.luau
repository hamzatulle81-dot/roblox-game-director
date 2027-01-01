-- Supplied frame durations in milliseconds, in capture order. No live telemetry.
return function(durations, budget)
    assert(#durations > 0 and budget > 0 and budget < math.huge, "Expected samples and budget")
    local sorted,elapsed,over,consecutive,longest,worst = {},0,0,0,0,1
    for i,ms in ipairs(durations) do
        assert(type(ms)=="number" and ms > 0 and ms < math.huge, "Invalid frame")
        sorted[i] = ms
        elapsed += ms
        if ms > durations[worst] then worst = i end
        if ms > budget then
            over += 1
            consecutive += 1
            longest = math.max(consecutive,longest)
        else consecutive = 0 end
    end
    table.sort(sorted)
    local function percentile(q) return sorted[math.ceil(q*#sorted)] end
    return {count=#sorted,meanMs=elapsed/#sorted,fps=1000*#sorted/elapsed,
        medianMs=percentile(.50),p95Ms=percentile(.95),p99Ms=percentile(.99),
        worstIndex=worst,worstMs=durations[worst],over=over,longestRun=longest}
end
