-- Integration checks for an isolated, empty place. See tests/scenarios.md.
local S = game:GetService("ServerStorage").DirectorTools
local clearance = require(S.Clearance)
local framing = require(S.Framing)
local economy = require(S.Progression)
local sight = require(S.Sightlines)
local V, C = Vector3.new, CFrame.new
local fixture = Instance.new("Folder")
fixture.Name = "DirectorTemporaryCases"
fixture.Parent = workspace

local function block(name, center, size)
    local o = Instance.new("Part")
    o.Anchored = true
    o.Name = name
    o.Position = center
    o.Size = size
    o.Parent = fixture
    return o
end

local passed = {}
local function test(name, condition)
    assert(condition, name)
    table.insert(passed, name)
end

local ok, problem = pcall(function()
    local start, finish = V(0,150,0), V(0,150,-40)
    local line = {C(start), C(finish)}
    local box = V(8,4,10)
    block("Road", V(0,147,-20), V(60,1,80))
    local rock = block("Overhang", V(3.75,150,-20), V(1,6,0.25))
    test("centerline misses overhang", sight({start},{finish},nil)[1].clear)
    local r = clearance(line, box, {spacing = 40})
    test("width catches thin overhang", #r.findings == 1 and r.findings[1].part == rock
        and r.findings[1].sweepHit)
    test("exclude vehicle", #clearance(line, box, {ignore = {rock}}).findings == 0)
    rock.CanCollide = false
    test("decorative part ignored", #clearance(line, box).findings == 0)
    local initial = block("Start", start, V(1,1,1))
    test("already touching", clearance(line, box).findings[1].possibleOverlap)
    initial:Destroy()
    local post = block("Turn", start + V(3.45,0,3.45), V(.25,1,.25))
    local turn = clearance({C(start), C(start)*CFrame.Angles(0,math.pi/2,0)},V(2,3,12))
    test("rotation only", #turn.findings == 1 and turn.findings[1].part == post)
    post:Destroy()
    test("after move", #clearance(line, box).findings == 0)
    test("invalid stride", not pcall(clearance, line, box, {spacing = 0}))

    local v = Vector2.new(1600,900)
    local frame = framing(C(),90,v,{V(0,0,-10),V(0,0,1),V(15,0,-10),V(0,12,-10)})
    test("center pixel", (frame.samples[1].pixel - v/2).Magnitude < .01)
    test("offscreen and behind", frame.inside == 2 and frame.samples[2].pixel == nil
        and frame.samples[4].margin < 0)
    local safe = framing(C(),90,v,{V(15,0,-10)},Rect.new(100,0,1400,900))
    test("HUD occlusion", safe.inside == 0 and safe.samples[1].margin < 0)
    test("portrait", framing(C(),90,Vector2.new(900,1600),{V(15,0,-10)}).inside == 0)
    local camera = CFrame.lookAt(start, start + V(1,0,0))
    test("local camera axes", framing(camera,65,v,{start + V(12,0,0)}).inside == 1)
    test("bad projection", not pcall(framing, C(),180,v,{start}))

    local curve = economy({balance=1,income=4,upkeep=1},{{cost=11,addIncome=2},{cost=12}})
    test("integer rounding", curve.rows[1].waitTicks == 4 and curve.rows[1].balance == 2)
    test("carry and payback", curve.elapsed == 6 and curve.rows[1].paybackTicks == 6)
    local blocked = economy({balance=5,income=0},{{cost=5},{cost=8}})
    test("zero income", blocked.blockedAt == 2 and blocked.deficit == 8)
    local loss = economy({balance=0,income=3},{{cost=6,addUpkeep=4},{cost=1}})
    test("income trap", loss.net == -1 and loss.blockedAt == 2)
    test("free rescue", economy({balance=0,income=0},{{cost=0,addIncome=2},{cost=5}}).elapsed == 3)
    test("reject negative cost", not pcall(economy,{balance=0,income=1},{{cost=-1}}))
end)
fixture:Destroy()
assert(ok, tostring(problem))
return passed
