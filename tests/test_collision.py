import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.environment import CollisionTracker, Environment  # noqa: E402
from src.obstacles import Obstacle  # noqa: E402
from src.robot import Robot  # noqa: E402


def test_single_bump():
    env = Environment(obstacles=[Obstacle(0.5, 0.0, 0.2)])
    robot = Robot(0.0, 0.0, 0.0, radius=0.15)
    tracker = CollisionTracker()

    contact_steps = 0
    for _ in range(20):
        robot.step(1.0, 1.0, 0.05)
        touching = env.in_contact(robot.x, robot.y, robot.radius)
        contact_steps += touching
        tracker.update(touching)

    assert contact_steps > 1  # contact lasts many steps...
    assert tracker.collision_count == 1  # ...but counts as one collision
