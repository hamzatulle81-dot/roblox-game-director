-- Idealized sequential purchases. All inputs are integer ticks or currency units.
-- A purchase is made at the first affordable tick. New rates apply from the next tick.
return function(start, steps)
    local function units(n)
        return type(n) == "number" and n >= 0 and n <= 1e12 and n % 1 == 0
    end
    assert(units(start.balance) and units(start.income) and units(start.upkeep or 0), "Invalid start")
    local balance, rate, upkeep = start.balance, start.income, start.upkeep or 0
    local rows, elapsed = {}, 0
    for i, step in ipairs(steps) do
        assert(units(step.cost) and units(step.addIncome or 0) and units(step.addUpkeep or 0),
            "Invalid step " .. i)
        local net = rate - upkeep
        local short = math.max(0, step.cost - balance)
        if short > 0 and net <= 0 then
            return {rows = rows, blockedAt = i, deficit = short, elapsed = elapsed, net = net}
        end
        local waitTicks = if short == 0 then 0 else math.ceil(short / net)
        elapsed += waitTicks
        balance += waitTicks * net - step.cost
        rate += step.addIncome or 0
        upkeep += step.addUpkeep or 0
        assert(units(balance) and units(rate) and units(upkeep) and units(elapsed), "Scale exceeded")
        local gain = rate - upkeep - net
        rows[i] = {
            index = i, elapsed = elapsed, waitTicks = waitTicks, balance = balance,
            net = rate - upkeep,
            paybackTicks = if gain > 0 then math.ceil(step.cost/gain) else nil,
        }
    end
    return {rows = rows, elapsed = elapsed, net = rate - upkeep}
end
