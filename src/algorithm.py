"""Fixed stop-and-turn plus goal-seeking controller (identical in every
condition; only the sensor's max range changes)."""

import math

from src import config
from src.robot import wrap_to_pi

GOAL_SEEK = "goal_seek"
TURN = "turn"

_EPS = 1e-9  # guards against float drift in the turn timer


class AvoidanceController:
    """Two-mode controller.

    goal_seek: steer toward the goal at constant forward speed.
    turn:      spin in place for exactly TURN_DURATION seconds, then return
               to goal_seek. The sensor is not consulted during a turn; it is
               read again on the first goal_seek step afterward, so a second
               turn happens if the obstacle is still detected.
    """

    def __init__(self, max_range):
        self.max_range = max_range
        self.mode = GOAL_SEEK
        self.turn_timer = 0.0

    def reset(self):
        self.mode = GOAL_SEEK
        self.turn_timer = 0.0

    def command(self, reading, x, y, theta, goal_x, goal_y, dt=config.DT):
        """Return (v_left, v_right) for this timestep."""
        if self.mode == GOAL_SEEK and reading < self.max_range:
            self.mode = TURN
            self.turn_timer = config.TURN_DURATION

        if self.mode == TURN:
            v_left = -config.TURN_VELOCITY
            v_right = +config.TURN_VELOCITY
            self.turn_timer -= dt
            if self.turn_timer <= _EPS:
                self.mode = GOAL_SEEK
            return v_left, v_right

        angle_to_goal = math.atan2(goal_y - y, goal_x - x)
        angle_error = wrap_to_pi(angle_to_goal - theta)
        omega = max(-config.MAX_OMEGA,
                    min(config.MAX_OMEGA, config.K_ANGLE * angle_error))
        v = config.MAX_FORWARD_SPEED

        v_left = v - omega * config.WHEEL_BASE / 2.0
        v_right = v + omega * config.WHEEL_BASE / 2.0
        return v_left, v_right
