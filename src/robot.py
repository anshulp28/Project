"""Differential-drive robot with the exact kinematics update from the spec."""

import math

from src import config


def wrap_to_pi(angle):
    """Wrap an angle in radians to the interval [-pi, pi)."""
    return (angle + math.pi) % (2.0 * math.pi) - math.pi


class Robot:
    """Pose (x, y, theta) of a differential-drive robot.

    No noise, friction, or slip: the pose changes only through step().
    """

    def __init__(self, x=0.0, y=0.0, theta=0.0,
                 radius=config.ROBOT_RADIUS, wheel_base=config.WHEEL_BASE):
        self.x = x
        self.y = y
        self.theta = theta
        self.radius = radius
        self.wheel_base = wheel_base

    def step(self, v_left, v_right, dt=config.DT):
        """Advance the pose by one timestep given the two wheel speeds."""
        v = (v_left + v_right) / 2.0
        omega = (v_right - v_left) / self.wheel_base

        self.x += v * math.cos(self.theta) * dt
        self.y += v * math.sin(self.theta) * dt
        self.theta += omega * dt
        self.theta = wrap_to_pi(self.theta)

    def distance_to(self, px, py):
        return math.hypot(px - self.x, py - self.y)
