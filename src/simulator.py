"""Runs one fully independent trial and returns its result row."""

import math
import random

from src import config
from src.algorithm import AvoidanceController
from src.environment import CollisionTracker, Environment
from src.robot import Robot
from src.sensor import Sensor


def make_seed(trial_id, condition_index):
    return trial_id * 1000 + condition_index


def draw_start_pose(seed):
    """Seed the RNG and draw the randomized start pose (x, y, theta)."""
    random.seed(seed)
    start_x = config.START_X + random.uniform(-config.START_X_OFFSET,
                                              config.START_X_OFFSET)
    start_y = config.START_Y + random.uniform(-config.START_Y_OFFSET,
                                              config.START_Y_OFFSET)
    start_theta = config.START_THETA + math.radians(
        random.uniform(-config.START_THETA_OFFSET_DEG,
                       config.START_THETA_OFFSET_DEG))
    return start_x, start_y, start_theta


def run_trial(trial_id, condition_index, record_path=False):
    """Run one trial. Everything is rebuilt from scratch, so no state is
    carried between trials.

    Returns a dict keyed by config.CSV_COLUMNS. If record_path is True the
    dict also holds a "path" list of (x, y) points (used for plotting).
    """
    condition, sensor_range = config.CONDITIONS[condition_index]
    seed = make_seed(trial_id, condition_index)
    start_x, start_y, start_theta = draw_start_pose(seed)

    env = Environment()
    robot = Robot(start_x, start_y, start_theta)
    sensor = Sensor(sensor_range)
    controller = AvoidanceController(sensor_range)
    tracker = CollisionTracker()

    steps = 0
    path = [(robot.x, robot.y)] if record_path else None

    while steps < config.MAX_STEPS and not env.at_goal(robot.x, robot.y):
        reading = sensor.read(robot.x, robot.y, robot.theta, env.obstacles)
        v_left, v_right = controller.command(
            reading, robot.x, robot.y, robot.theta,
            env.goal_x, env.goal_y, config.DT)
        robot.step(v_left, v_right, config.DT)
        tracker.update(env.in_contact(robot.x, robot.y, robot.radius))
        steps += 1
        if record_path:
            path.append((robot.x, robot.y))

    row = {
        "trial_id": trial_id,
        "condition": condition,
        "sensor_range": sensor_range,
        "seed": seed,
        "start_x": start_x,
        "start_y": start_y,
        "start_theta": start_theta,
        "collisions": tracker.collision_count,
        "reached_goal": 1 if env.at_goal(robot.x, robot.y) else 0,
        "time": round(steps * config.DT, 2),
        "final_x": robot.x,
        "final_y": robot.y,
    }
    if record_path:
        row["path"] = path
    return row
