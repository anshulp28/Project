import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest  # noqa: E402

from src.robot import Robot  # noqa: E402

DT = 0.05


def test_straight_line():
    robot = Robot(0.0, 0.0, 0.0)
    for _ in range(20):
        robot.step(0.5, 0.5, DT)
    assert robot.theta == pytest.approx(0.0, abs=1e-12)
    assert robot.x == pytest.approx(0.5, abs=1e-9)
    assert robot.y == pytest.approx(0.0, abs=1e-12)


def test_turn_in_place():
    robot = Robot(1.0, 2.0, 0.0)
    for _ in range(10):
        robot.step(-0.2, 0.2, DT)
    assert robot.x == pytest.approx(1.0, abs=1e-9)
    assert robot.y == pytest.approx(2.0, abs=1e-9)
    # omega = 0.4 / 0.2 = 2.0 rad/s for 0.5 s -> 1.0 rad
    assert robot.theta == pytest.approx(1.0, abs=1e-9)


def _circumcenter(a, b, c):
    ax, ay = a
    bx, by = b
    cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay)
          + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx)
          + (cx**2 + cy**2) * (bx - ax)) / d
    return ux, uy


def test_circle_radius():
    # v = 0.5, omega = 2.0 -> ideal radius v / omega = 0.25 m
    robot = Robot(0.0, 0.0, 0.0)
    points = [(robot.x, robot.y)]
    for _ in range(1000):
        robot.step(0.3, 0.7, DT)
        points.append((robot.x, robot.y))

    # Fit a circle through three well-separated points
    cx, cy = _circumcenter(points[0], points[20], points[40])
    radius = math.hypot(points[0][0] - cx, points[0][1] - cy)
    assert radius == pytest.approx(0.25, abs=0.002)

    # All 1000 steps stay on that same circle (no drift, no spiral)
    for (px, py) in points:
        assert math.hypot(px - cx, py - cy) == pytest.approx(radius, abs=1e-6)

    # Closure: after ~one revolution (63 steps = 6.3 rad) the robot is
    # back near where it started.
    closure_error = math.hypot(points[63][0] - points[0][0],
                               points[63][1] - points[0][1])
    assert closure_error < 0.01
