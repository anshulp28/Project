"""Fixed circular obstacles."""

from dataclasses import dataclass

from src import config


@dataclass(frozen=True)
class Obstacle:
    x: float
    y: float
    radius: float = config.OBSTACLE_RADIUS


def make_obstacles():
    """Return the five fixed obstacles on the y = x diagonal."""
    return [Obstacle(x, y, config.OBSTACLE_RADIUS)
            for (x, y) in config.OBSTACLE_POSITIONS]
