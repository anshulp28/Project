# Development Log

## 2026-12-14 - Initial build

Built the full simulation, experiment runner, analysis scripts, and unit tests
from the project spec. All parameters in `src/config.py` match the spec.

### Interpretation decisions

These points were not fully pinned down by the spec, so here is what the code does:

1. **Turn timer.** The sensor is only checked while in goal-seek mode. A turn
   runs for exactly 0.4 s (8 timesteps) and is never extended mid-turn. On the
   first goal-seek step afterward the sensor is read again, so a second turn
   happens if the obstacle is still detected ("turn twice").
2. **Trial IDs.** `trial_id` runs 1-300 across the whole experiment
   (short = 1-100, medium = 101-200, long = 201-300). Seed is
   `trial_id * 1000 + condition_index`, so each condition gets different
   random start poses (the conditions are not paired on identical starts).
3. **Time.** Simulated time is `steps * dt` (integer step count) to avoid
   floating-point drift. The timeout is exactly 6000 steps.
4. **Obstacles are not solid.** The spec defines contact only for counting
   purposes, so the robot can pass through an obstacle while in contact; there
   is no physical collision response. There are also no wall checks; the
   robot never leaves the arena in practice.
5. **Sensor inside an obstacle.** If the robot center is inside an obstacle
   circle, the ray's exit point is the minimum positive intersection.

### Discrepancy to review before writing up Methods

The spec says a 0.4 s turn at wheel speeds -0.2 / +0.2 m/s gives
"approximately 69 degrees". With wheel base 0.2 m, omega = 0.4 / 0.2 =
2.0 rad/s, so 0.4 s gives **0.8 rad = 45.8 degrees**. (The spec's own
`test_turn_in_place` confirms omega = 2.0 rad/s.) A 69 degree turn would
need about 0.6 s. The code keeps the specified parameters unchanged; the
"69 degrees" wording in the paper should either be corrected to ~46 degrees,
or `TURN_DURATION` changed to 0.6 s.

### Results of the first full run

| Condition | Range | Mean collisions | SD | Reached goal |
|-----------|-------|-----------------|------|--------------|
| short     | 0.5 m | 4.46 | 0.94 | 100/100 |
| medium    | 0.8 m | 4.37 | 0.76 | 100/100 |
| long      | 1.2 m | 4.51 | 0.56 | 100/100 |

One-way ANOVA: F = 0.85, p = 0.43 (not significant), so Tukey HSD was not run.
Collisions cap at 5 because there are five obstacles and the robot clips
nearly every one of them on its way along the diagonal.

### Validation

- 7/7 unit tests pass.
- Running the experiment twice produced byte-identical CSVs.
- `data/results.csv` has 300 rows plus a header and all 12 columns.
- Within-condition standard deviation is nonzero in every condition.
- All 300 trials reached the goal.
