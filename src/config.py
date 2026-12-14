"""All simulation constants in one place. Do not change these values:
they match the Methods section of the study."""

import math
from pathlib import Path

# ---------------------------------------------------------------- paths
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIGURES_DIR = ROOT / "figures"
ANALYSIS_DIR = ROOT / "analysis"
RESULTS_CSV = DATA_DIR / "results.csv"
SUMMARY_TXT = ANALYSIS_DIR / "summary.txt"
BAR_CHART_PNG = FIGURES_DIR / "collisions_by_range.png"

# ---------------------------------------------------------------- arena
ARENA_SIZE = 10.0  # m, square from (0, 0) to (10, 10)

# ---------------------------------------------------------------- start pose (before randomization)
START_X = 0.5
START_Y = 0.5
START_THETA = math.pi / 4  # 45 degrees, facing the goal

# Randomization applied per trial
START_X_OFFSET = 0.3        # uniform(-0.3, +0.3) m
START_Y_OFFSET = 0.3        # uniform(-0.3, +0.3) m
START_THETA_OFFSET_DEG = 15.0  # uniform(-15, +15) degrees

# ---------------------------------------------------------------- goal
GOAL_X = 9.5
GOAL_Y = 9.5
GOAL_RADIUS = 0.3

# ---------------------------------------------------------------- obstacles
OBSTACLE_RADIUS = 0.2
OBSTACLE_POSITIONS = [
    (2.0, 2.0),
    (3.5, 3.5),
    (5.0, 5.0),
    (6.5, 6.5),
    (8.0, 8.0),
]

# ---------------------------------------------------------------- robot
ROBOT_RADIUS = 0.15
WHEEL_BASE = 0.2
MAX_FORWARD_SPEED = 0.5   # m/s (goal-seeking forward speed v)
MAX_OMEGA = 1.5           # rad/s

# ---------------------------------------------------------------- algorithm
K_ANGLE = 2.0
TURN_VELOCITY = 0.2       # m/s, wheels run at -0.2 / +0.2 in turn mode
TURN_DURATION = 0.4       # s

# ---------------------------------------------------------------- simulation
DT = 0.05                 # s
TRIAL_TIMEOUT = 300.0     # simulated seconds
MAX_STEPS = int(round(TRIAL_TIMEOUT / DT))  # 6000 steps; avoids float drift

# ---------------------------------------------------------------- conditions
# (name, max sensor range in meters); list index is the condition_index.
CONDITIONS = [
    ("short", 0.5),
    ("medium", 0.8),
    ("long", 1.2),
]
TRIALS_PER_CONDITION = 100

# ---------------------------------------------------------------- CSV
CSV_COLUMNS = [
    "trial_id",
    "condition",
    "sensor_range",
    "seed",
    "start_x",
    "start_y",
    "start_theta",
    "collisions",
    "reached_goal",
    "time",
    "final_x",
    "final_y",
]
