-- Small directed graph with nonnegative travel times in seconds.
-- An edge is {from, to, seconds}. Supply the reverse edge if it is legal.
return function(nodes, links, origin, destination)
    local has, forward, reverse = {}, {}, {}
    for _, n in ipairs(nodes) do
        assert(type(n) == "string" and n ~= "" and not has[n], "Invalid or duplicate node")
        has[n], forward[n], reverse[n] = true, {}, {}
    end
    assert(has[origin] and has[destination] and #nodes <= 1000, "Check endpoints and size")
    for _, link in ipairs(links) do
        local a,b,t = link[1],link[2],link[3]
        assert(has[a] and has[b] and type(t) == "number" and t >= 0 and t < math.huge, "Bad link")
        table.insert(forward[a],{b,t})
        table.insert(reverse[b],{a,t})
    end
    local function travel(graph, first)
        local cost, previous, visited = {[first] = 0}, {}, {}
        for _ = 1, #nodes do
            local selected, shortest = nil, math.huge
            for _, n in ipairs(nodes) do
                if not visited[n] and cost[n] and cost[n] < shortest then
                    selected, shortest = n, cost[n]
                end
            end
            if not selected then break end
            visited[selected] = true
            for _, link in ipairs(graph[selected]) do
                local nextNode, total = link[1], shortest + link[2]
                if total < (cost[nextNode] or math.huge) then
                    cost[nextNode], previous[nextNode] = total, selected
                end
            end
        end
        return cost, previous
    end
    local out, parent = travel(forward, origin)
    local back = travel(reverse, origin)
    local exits = travel(reverse, destination)
    local route, unreachable, trapped, oneWay = {}, {}, {}, {}
    if out[destination] then
        local current = destination
        while current do
            table.insert(route,1,current)
            current = parent[current]
        end
    end
    for _, n in ipairs(nodes) do
        if not out[n] then table.insert(unreachable,n)
        else
            if not exits[n] then table.insert(trapped,n) end
            if not back[n] then table.insert(oneWay,n) end
        end
    end
    return {seconds = out[destination], route = route, fromStart = out, toStart = back,
        unreachable = unreachable, noFinish = trapped, noReturn = oneWay}
end
