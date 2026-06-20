# Wearable Device Battery Scheduler

## Problem Understanding

We have a wearable device that runs tasks one after another in a fixed order. Each task uses battery continuously while it runs. Between tasks, we can pause and let the device charge. The question is — what is the least amount of total time needed to finish all tasks?

We're given the battery capacity, starting battery level, a list of tasks (each with a duration and drain rate), and how fast it charges when idle. If it's not possible to complete all tasks no matter what, we return -1.


## Approach

My first thought was — do we need to think ahead and plan when to charge? After thinking about it, I realized no. The best strategy is simple: only charge when you absolutely have to, and charge just enough to get through the next task. Charging extra only adds unnecessary idle time.

So for each task I ask:
1. How much battery does this task need? (`duration * drainRate`)
2. Can even a full battery handle it? If not, it's impossible.
3. Do I have enough right now? If not, charge the minimum needed.
4. Run the task and update the battery.


## Algorithm

battery = initialBattery
total_idle = 0

for each task [duration, drainRate]:
    energy_needed = duration * drainRate

    if energy_needed > batteryCapacity:
        return -1

    if battery < energy_needed:
        if chargeRate <= 0:
            return -1
        idle_time = (energy_needed - battery) / chargeRate
        total_idle += idle_time
        battery += idle_time * chargeRate

    battery -= energy_needed

return round(sum of all durations + total_idle, 1)

## Design Decisions

- Went with a greedy approach — charging more than the minimum only wastes time, so there's no reason to do it.
- Tasks are processed in order since the problem doesn't allow reordering.
- No extra data structures needed — just tracking battery level and accumulated idle time is enough.
- Handled `chargeRate <= 0` explicitly to avoid a divide-by-zero crash and also because a negative charge rate doesn't make physical sense.


## Assumptions

- All input values (duration, drainRate, capacity, initialBattery, chargeRate) are non-negative.
- Battery drains and charges at a constant rate — no sudden jumps.
- A task needs the full energy available before it starts — it can't start and pause midway to charge.
- Charging only happens between tasks, not during them.


## Correctness

- Battery never goes below 0 — before each task, we make sure there's exactly enough energy to run it.
- Battery never exceeds capacity — if a task needs more than the full capacity, we return -1 early. Otherwise we only charge up to what's needed, which is always within capacity.
- Tasks run in the right order — the loop goes through them sequentially.
- Impossible cases are handled — we catch both when the task energy exceeds capacity and when we need to charge but can't.
- Total idle time is minimized — we never charge more than the bare minimum before each task.


## Complexity Analysis

Complexity
Time: O(n) 
Space: O(1) 

We loop through the task list once and only keep track of a couple of variables, so both time and space are as efficient as possible.


## Test Cases

| Test | Input | Expected Output |
| No idle needed | capacity=100, init=100, tasks=[[5,10]], rate=2 | 5.0 |
| Charge between tasks | capacity=100, init=50, tasks=[[10,5],[10,8]], rate=2 | 60.0 |
| Impossible task | capacity=50, init=50, tasks=[[10,6]], rate=2 | -1 |
| Start with empty battery | capacity=100, init=0, tasks=[[10,5]], rate=2 | 35.0 |
| Multiple charges | capacity=60, init=10, tasks=[[5,10],[5,10]], rate=5 | 28.0 |
| No tasks | capacity=100, init=50, tasks=[], rate=2 | 0.0 |
| Zero charge rate, insufficient | capacity=100, init=20, tasks=[[10,5]], rate=0 | -1 |
| Zero charge rate, sufficient | capacity=100, init=50, tasks=[[10,5]], rate=0 | 10.0 |

### Walkthrough: Charge between tasks

- Task 1 needs 50 mAh, battery is at 50 — runs fine, battery hits 0 after.
- Task 2 needs 80 mAh, battery is at 0 — need to charge 80 mAh at rate 2, that's 40 seconds of idle.
- Task 2 runs, battery drops back to 0.
- Total = 10 + 40 + 10 = **60.0**

### Walkthrough: Start with empty battery

- Task 1 needs 50 mAh, battery starts at 0 — charge 50 mAh at rate 2, that's 25 seconds idle.
- Task 1 runs for 10 seconds, battery drops to 0.
- Total = 25 + 10 = **35.0**


## How to Run

Make sure Python 3 is installed, then just run:

bash
python solution.py

All test cases are included at the bottom of the file and will print results automatically.

Expected output:

No idle needed: 5.0  ->  PASS
Charge between tasks: 60.0  ->  PASS
Impossible task: -1  ->  PASS
Start with empty battery: 35.0  ->  PASS
Multiple charges: 28.0  ->  PASS
No tasks: 0.0  ->  PASS
Zero charge rate insufficient: -1  ->  PASS
Zero charge rate sufficient: 10.0  ->  PASS
