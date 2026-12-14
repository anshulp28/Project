import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest  # noqa: E402

from src.obstacles import Obstacle  # noqa: E402
from src.sensor import Sensor  # noqa: E402


def test_sensor_hit():
    sensor = Sensor(max_range=2.0)
    reading = sensor.read(0.0, 0.0, 0.0, [Obstacle(1.0, 0.0, 0.2)])
    assert reading == pytest.approx(0.8, abs=0.01)


def test_sensor_miss():
    sensor = Sensor(max_range=2.0)
    reading = sensor.read(0.0, 0.0, 0.0, [Obstacle(3.0, 0.0, 0.2)])
    assert reading == 2.0


def test_sensor_multiple():
    sensor = Sensor(max_range=2.0)
    obstacles = [Obstacle(1.5, 0.0, 0.2), Obstacle(0.8, 0.0, 0.2)]
    reading = sensor.read(0.0, 0.0, 0.0, obstacles)
    assert reading == pytest.approx(0.6, abs=0.01)  # nearer obstacle's edge
