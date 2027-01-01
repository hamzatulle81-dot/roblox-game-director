# Progression and balance

Use only when the brief includes progression or economy. For a pure map, design visual progression through change in scale, rhythm or spatial options. Do not insert a currency loop.

## Define the learning sequence

Show a goal in the world. Let the player try a safe action. Make the first result visible. Then introduce a choice with a cost the player understands. A fishing game might offer a longer cast that reaches a channel or a quieter float that reveals shy fish nearby. Test that each choice changes what the player does next.

Separate mastery, access and expression. A player may improve timing, open a new route or decorate a boat. Avoid making all three depend on one escalating number. Check that a returning player can rediscover the next useful action from the world and existing interface.

## Model before tuning

Choose a time unit and use it consistently. List starting balance, fixed income, recurring costs, one-time purchases, active effort, travel time and uncertainty. Measure time between meaningful choices. Compare at least a cautious path and an efficient path if both exist. Avoid arbitrary universal milestones.

For a deterministic chain, the wait for an upgrade is the positive shortfall divided by net income, rounded up to whole ticks. Carry leftover balance. If the balance is insufficient and net income is nonpositive, inspect the actual recovery mechanic. State when active play, caps, randomness or alternate choices invalidate the estimate.

**Worked case.** A dock starts with 1 token, produces 4 per tide and costs 1 to maintain. A net upgrade costs 11 and adds 2 income. It is affordable after 4 tides, leaving 2. A 12-token permit then takes 2 more tides. Adding an upkeep of 6 instead would create negative income and block this permit without another source. Test either reducing the recurring cost or allowing a manual delivery. Preserve the intended tradeoff.

Use the [progression helper](progression.luau) for fixed rates. Payback counts ticks to recover purchase price from incremental net gain alone. An upgrade can be useful for content access despite having no positive payback. Do not use these numbers as actual player retention or playtime.

## Challenge and randomness

For independent rolls with fixed probability p, the chance of at least one success after n eligible attempts is `1 - (1 - p)^n`. At 10% per attempt, 10 attempts still leave about a 35% chance of none. If pity, mutually exclusive rewards or changing odds apply, use the real transition rules. Check worst-case access, duplicate handling and what a failed attempt teaches.

Trace reward eligibility, inventory capacity, duplicate collection, disconnects and data recovery. Test a zero balance, the minimum successful amount and an overspend attempt. Use an isolated copy for persistence checks. For purchases or randomized paid items, consult current platform guidance and the creator's explicit requirements before implementation.
