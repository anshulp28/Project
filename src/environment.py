"""The world: obstacles, goal, contact checks, and collision counting."""

import math

from src import config
from src.obstacles import make_obstacles


class Environment:
    def __init__(self, obstacles=None,
                 goal=(config.GOAL_X, config.GOAL_Y),
                 goal_radius=config.GOAL_RADIUS):
        self.obstacles = make_obstacles() if obstacles is None else obstacles
        self.goal_x, self.goal_y = goal
        self.goal_radius = goal_radius

    def in_contact(self, x, y, robot_radius):
        """True if the robot circle overlaps any obstacle circle."""
        return any(
            math.hypot(x - ob.x, y - ob.y) < robot_radius + ob.radius
            for ob in self.obstacles
        )

    def distance_to_goal(self, x, y):
        return math.hypot(self.goal_x - x, self.goal_y - y)

    def at_goal(self, x, y):
        return self.distance_to_goal(x, y) < self.goal_radius


class CollisionTracker:
    """Counts only no-contact -> contact transitions, so sustained contact
    is one collision, not one per timestep."""

    def __init__(self):
        self.collision_count = 0
        self.was_in_contact = False

    def update(self, in_contact):
        if in_contact and not self.was_in_contact:
            self.collision_count += 1
        self.was_in_contact = in_contact
        return self.collision_count
