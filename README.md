# Sensor Range vs. Collision Rate

A from-scratch, pure-Python 2D simulation that tests how the maximum
detection range of a robot's distance sensor affects how often the robot
collides with obstacles.

## Research question

> To what extent does maximum simulated sensor-detection range affect the
> collision rate of a mobile robot using a fixed obstacle-avoidance algorithm
> in a standardized environment?

## Design in brief

- **Robot:** differential-drive, radius 0.15 m, wheel base 0.2 m.
- **Environment:** 10 m x 10 m arena, goal at (9.5, 9.5), five circular
  obstacles (radius 0.2 m) on the diagonal at (2, 2), (3.5, 3.5), (5, 5),
  (6.5, 6.5), (8, 8).
- **Sensor:** a single ray from the robot center along its heading, exact
  ray-circle intersection, no noise.
- **Independent variable:** maximum sensor range, 0.5 m (short), 0.8 m
  (medium), 1.2 m (long).
- **Dependent variable:** number of collision events per trial (a collision is
  a transition from no contact to contact).
- **Algorithm (fixed):** drive toward the goal; when the sensor reads less than
  its maximum range, turn in place for 0.4 s, then resume goal seeking.
- **Trials:** 300 total, 100 per condition. Only the starting position
  (+/- 0.3 m) and heading (+/- 15 degrees) are random, seeded by
  `trial_id * 1000 + condition_index`, so every run is reproducible.
- **Analysis:** one-way ANOVA, then Tukey HSD if p < 0.05.

There is no sensor noise, friction, or wheel slip on purpose: the only
randomness is the start pose, so any difference between conditions comes from
sensor range alone.

## Repository layout

```
src/          simulation modules (config, robot, sensor, obstacles,
              algorithm, environment, simulator, logger)
experiments/  run_experiment.py - runs all 300 trials
analysis/     analyze.py (stats + chart), visualize.py (trajectory plots)
tests/        unit tests for kinematics, sensor, and collision counting
data/         results.csv (one row per trial)
figures/      generated charts
docs/         devlog.md
```

## Quick start

```bash
pip install -r requirements.txt
pytest tests/
python experiments/run_experiment.py
python analysis/analyze.py
```

Outputs: `data/results.csv`, `figures/collisions_by_range.png`,
`analysis/summary.txt`.

Optional: `python analysis/visualize.py` saves example robot paths to
`figures/example_trajectories.png`.

## License

MIT - see `LICENSE`.
