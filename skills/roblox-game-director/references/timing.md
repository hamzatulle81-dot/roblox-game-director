# Timing, animation and readable decisions

## Measure what the player can act on

Place these moments on one timeline using the same clock and units. The cue becomes identifiable, control becomes available, the action stops being legal, feedback appears and recovery finishes. Separate network arrival from local animation time. A long telegraph can still be useless when most of it plays during control lockout.

Intersect the intervals for visibility, action eligibility and input availability. Subtract blockers such as an unavoidable camera transition. Compare the longest continuous remainder with the time the intended action actually needs. Use [Windows](lab.md) for supplied intervals. For a buffered input or an action that can pause and resume, model those rules separately.

**Worked example.** A moving animal is visible from 2.0 to 5.0 s. The camera settles at 2.5 and the action closes at 4.8. A branch obscures the view from 3.4 to 4.0. The usable spans are 0.9 and 0.8 seconds. A continuous one-second focus fails despite 1.7 seconds of total visibility. Move the branch, reduce the focus requirement if allowed, or expose the animal sooner. Test the same camera and path phase again.

## Choreograph contact

- Locomotion — match the stride to the distance covered. Track a planted foot relative to the moving platform. Recheck on a slope and at reduced speed.
- Vehicles — use wheel radius and actual travel to check rotation. A non-slipping wheel advancing distance d rotates by d/r radians. Allow deliberate slip. Compare tire contact, suspension and camera response through the same bend.
- Tools — set a grip and a working end. Check approach, contact, exit and interruption from a side view and the real camera. Align the gameplay event with the intended contact window. Avoid double effects when prediction and confirmation meet.
- Creatures — lead turns with attention, shift weight before stepping and leave space for the tail or wings. Change pauses and posture by species. Avoid identical loops with synchronized phase resets.
- Feedback — cue intent immediately. Reserve the strongest response for the confirmed result. Use a separate readable miss or rejection. Preserve the user's audio workflow and use approved assets only.

## Diagnose repeated frustration

Compare an early input, the last valid input, the first invalid input and a late acknowledgment. Record whether the player could see the distinction. Fix cue timing before making the challenge uniformly easier. For cooperative challenges check each participant's view and the delay between one person's signal and the other's opportunity.
