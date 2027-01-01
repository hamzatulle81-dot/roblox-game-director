-- Audit an ordered, complete trace of one non-overlapping resource.
-- Supply unique action IDs for each generation. A late received request is not a mutation.
return function(events, closed)
    local active, seen, terminal, applied = nil,{},{},{}
    local issues = {}
    local function issue(i,id,kind)
        table.insert(issues,{index=i,id=id,kind=kind})
    end
    for i,e in ipairs(events) do
        local id, op = e.id, e.op
        assert(type(id)=="string" and id~="", "Expected a generation ID")
        if op == "begin" then
            if seen[id] then issue(i,id,"reused")
            elseif active then issue(i,id,"overlap")
            else seen[id],active = true,id end
        elseif op == "apply" or op == "end" or op == "cancel" then
            if op == "apply" and applied[id] then issue(i,id,"duplicateApply")
            elseif op ~= "apply" and terminal[id] then issue(i,id,"duplicateClose")
            elseif active ~= id then
                issue(i,id,if seen[id] then "stale" else "unknown")
            elseif op == "apply" then applied[id] = true
            else terminal[id],active = op,nil end
        elseif op ~= "ignored" then error("Unexpected operation at index "..i) end
    end
    if closed and active then issue(#events+1,active,"unfinished") end
    return {issues=issues,active=active,terminal=terminal}
end
