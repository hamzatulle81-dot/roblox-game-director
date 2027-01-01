-- Run only in an empty Studio test place. See scenarios.md for setup.
local check = require(game:GetService("ServerStorage").DirectorTools.Sightlines)
local fixture = Instance.new("Folder")
fixture.Name = "DirectorSightlineFixture"
fixture.Parent = workspace

local function spawnPart(position)
    local part = Instance.new("Part")
    part.Anchored = true
    part.Size = Vector3.new(4, 4, 1)
    part.Position = position
    part.Parent = fixture
    return part
end

local ok, problem = pcall(function()
    local eye = Vector3.new(0, 100, 0)
    local point = eye + Vector3.new(0, 0, -50)
    local target = spawnPart(point)
    assert(check({eye}, {point}, target)[1].clear, "Direct target")
    assert(check({eye}, {point}, fixture)[1].clear, "Descendant")
    local blocker = spawnPart(eye + Vector3.new(0, 0, -22))
    local blocked = check({eye}, {point}, target)[1]
    assert(not blocked.clear and math.abs(blocked.distance - 21.5) < 0.01, "Blocker")
    assert(check({eye}, {point}, target, {blocker})[1].clear, "Exclusion")
    local spread = check({eye, eye + Vector3.new(20, 0, 0)},
        {point, point + Vector3.new(15, 0, 0)}, nil)
    assert(#spread == 4 and spread[2].clear, "Unobstructed sample")
end)

fixture:Destroy()
assert(ok, tostring(problem))
print("Sightline checks passed")
