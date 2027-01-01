-- Integration fixture for an empty test place. No runtime installation.
local S = game:GetService("ServerStorage").DirectorTools
local support = require(S.Footing)
local path = require(S.RouteScan)
local layout = require(S.Layout)
local windows = require(S.Windows)
local trace = require(S.Lifecycle)
local stats = require(S.FrameBudget)
local passed = {}
local function check(label, condition)
    assert(condition, label)
    table.insert(passed, label)
end
local fixture = Instance.new("Folder")
fixture.Name = "DirectorAdvancedFixture"
fixture.Parent = workspace
local ok,msg = pcall(function()
    local function platform(x,y,a)
        local p = Instance.new("Part")
        p.Anchored = true
        p.Size = Vector3.new(8,1,8)
        p.CFrame = CFrame.new(x,y-.5,0)*CFrame.Angles(0,0,math.rad(a))
        p.Parent = fixture
        return p
    end
    local ground = platform(0,300,0)
    platform(12,299,0)
    platform(24,301,0)
    platform(36,300,35)
    local policy={above=3,below=4,maxGap=.3,maxRise=.3,maxSlope=27}
    local samples={}
    for i=0,4 do table.insert(samples,Vector3.new(i*12,300,0)) end
    local f=support(samples,policy)
    check("flat surface", f.samples[1].status=="supported" and f.failed==4)
    check("step down", f.samples[2].status=="drop")
    check("raised tile", f.samples[3].status=="rise")
    check("steep bank", f.samples[4].status=="slope")
    check("hole", f.samples[5].status=="missing")
    policy.ignore={ground}
    check("filter", support({samples[1]},policy).failed==1)
    policy.maxRise=30
    check("bad search tolerance", not pcall(support,samples,policy))

    local g=path({"A","B","C","D","E"},{{"A","C",10},{"A","B",2},{"B","C",1},
        {"C","A",4},{"B","D",0}},"A","C")
    check("travel time", g.seconds==3 and table.concat(g.route)=="ABC")
    check("unreachable", #g.unreachable==1 and g.unreachable[1]=="E")
    check("no exit", #g.noFinish==1 and g.noFinish[1]=="D")
    check("no return", #g.noReturn==1 and g.toStart.B==5)
    check("directed edges", path({"A","B"},{{"B","A",1}},"A","B").seconds==nil)
    check("zero route", path({"A"},{},"A","A").seconds==0)
    check("bad edge", not pcall(path,{"A"},{{"A","A",-2}},"A","A"))

    local hud=layout(Rect.new(10,0,300,180),{
        {id="play",box=Rect.new(10,10,60,60),touch=true},
        {id="hint",box=Rect.new(50,50,70,70),touch=true},
        {id="exit",box=Rect.new(70,0,301,50)},
    },Vector2.new(40,40))
    check("inset bounds", #hud.clipped==1 and hud.clipped[1]=="exit")
    check("touch size", #hud.small==1 and hud.small[1]=="hint")
    check("area", #hud.overlap==1 and hud.overlap[1].pixels==100)
    local entry={id="frame",box=Rect.new(10,10,20,20),layer="card"}
    local child={id="label",box=entry.box,layer=entry.layer}
    local safe=Rect.new(0,0,50,50)
    check("intentional nesting", #layout(safe,{entry,child},Vector2.zero).overlap==0)
    check("duplicate id", not pcall(layout,safe,{entry,entry},Vector2.zero))

    local cuts={{6,7},{2,4},{3,5}}
    local w=windows({{0,10},{1,9}},cuts,2)
    check("union of blockers",w.total==4 and #w.spans==3 and cuts[1][1]==6)
    check("exact fit",w.firstStart==7 and w.longest==2)
    check("split opportunity",not windows({{0,4}},{{1.8,2.2}},2).feasible)
    check("disjoint intervals",not windows({{1,2},{2,3}},{},0).feasible)
    check("all blocked",windows({{0,3}},{{-1,9}},1).total==0)
    check("bad interval",not pcall(windows,{{2,1}},{},1))

    local function run(events,closed)
        local list={}
        for token in string.gmatch(events,"%S+") do
            table.insert(list,{id=string.sub(token,1,1),op=string.sub(token,2)})
        end
        return trace(list,closed)
    end
    check("good ride",#run("Abegin Aapply Aend Bbegin Aignored Bcancel",true).issues==0)
    local late=run("Abegin Acancel Bbegin Aapply Bend",true)
    check("stale mutation",late.issues[1].kind=="stale" and late.terminal.B=="end")
    check("duplicate grant",run("Abegin Aapply Aapply Aend",true).issues[1].kind=="duplicateApply")
    check("duplicate close",run("Abegin Aend Aend",true).issues[1].kind=="duplicateClose")
    check("pending",run("Abegin",false).active=="A" and run("Abegin",true).issues[1].kind=="unfinished")
    check("foreign owner",run("Abegin Bbegin",false).issues[1].kind=="overlap")
    check("bad event",not pcall(run,"Abad",false))

    local ms={10,20,25,15,40,10}
    local summary=stats(ms,15)
    check("over budget", summary.over==3 and summary.longestRun==2)
    check("tail", summary.p95Ms==40 and summary.worstIndex==5 and ms[1]==10 and ms[2]==20)
    check("rate", summary.meanMs==20 and summary.fps==50)
    check("unrounded threshold",stats({16,17},1000/60).over==1)
    check("invalid timing",not pcall(stats,{0},16))
    check("empty timing",not pcall(stats,{},16))
end)
fixture:Destroy()
assert(ok,tostring(msg))
return passed
