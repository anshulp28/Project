"""Single-ray distance sensor using exact ray-circle intersection."""

import math


def ray_circle_distance(ox, oy, dx, dy, cx, cy, r):
    """Smallest positive distance along the ray (ox, oy) + t*(dx, dy) to the
    circle centered at (cx, cy) with radius r. (dx, dy) must be unit length.
    Returns None if the ray never hits the circle ahead of its origin.
    """
    fx = ox - cx
    fy = oy - cy
    b = fx * dx + fy * dy
    c = fx * fx + fy * fy - r * r
    disc = b * b - c
    if disc < 0.0:
        return None
    root = math.sqrt(disc)
    t_near = -b - root
    t_far = -b + root
    if t_near > 0.0:
        return t_near
    if t_far > 0.0:  # ray origin is inside the circle: exit point
        return t_far
    return None


class Sensor:
    """Noise-free range sensor along the robot heading, capped at max_range."""

    def __init__(self, max_range):
        self.max_range = max_range

    def read(self, x, y, theta, obstacles):
        """Return the nearest obstacle distance, or exactly max_range if
        nothing is hit within range."""
        dx = math.cos(theta)
        dy = math.sin(theta)
        nearest = self.max_range
        for ob in obstacles:
            t = ray_circle_distance(x, y, dx, dy, ob.x, ob.y, ob.radius)
            if t is not None and t < nearest:
                nearest = t
        return nearest
