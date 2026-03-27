"""
Example 2: Boids Flocking Algorithm
=====================================
Reynolds' classic flocking behavior emerges from 3 simple rules:
1. Separation: Steer to avoid crowding neighbors
2. Alignment: Steer towards average heading of neighbors
3. Cohesion: Steer towards average position of neighbors

Run: python examples/02_boids_flocking.py
"""

import random
import math


class Boid:
    """A single boid (bird-oid object) that follows flocking rules."""

    def __init__(self, x: float, y: float):
        angle = random.uniform(0, 2 * math.pi)
        self.x = x
        self.y = y
        self.vx = math.cos(angle) * 2
        self.vy = math.sin(angle) * 2
        self.max_speed = 4.0
        self.max_force = 0.3

    def distance_to(self, other: "Boid") -> float:
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

    def get_neighbors(self, flock: list, radius: float) -> list:
        return [b for b in flock if b is not self and self.distance_to(b) < radius]

    def separation(self, neighbors: list, min_dist: float = 15.0) -> tuple:
        """Steer away from nearby boids."""
        steer_x, steer_y = 0, 0
        for n in neighbors:
            d = max(self.distance_to(n), 0.1)
            if d < min_dist:
                steer_x += (self.x - n.x) / d
                steer_y += (self.y - n.y) / d
        return steer_x, steer_y

    def alignment(self, neighbors: list) -> tuple:
        """Steer towards average heading of neighbors."""
        if not neighbors:
            return 0, 0
        avg_vx = sum(n.vx for n in neighbors) / len(neighbors)
        avg_vy = sum(n.vy for n in neighbors) / len(neighbors)
        return avg_vx - self.vx, avg_vy - self.vy

    def cohesion(self, neighbors: list) -> tuple:
        """Steer towards center of mass of neighbors."""
        if not neighbors:
            return 0, 0
        avg_x = sum(n.x for n in neighbors) / len(neighbors)
        avg_y = sum(n.y for n in neighbors) / len(neighbors)
        return (avg_x - self.x) * 0.01, (avg_y - self.y) * 0.01

    def update(self, flock: list, world_size: float):
        neighbors = self.get_neighbors(flock, radius=50.0)

        sep = self.separation(neighbors)
        ali = self.alignment(neighbors)
        coh = self.cohesion(neighbors)

        # Apply weighted forces
        self.vx += sep[0] * 1.5 + ali[0] * 1.0 + coh[0] * 1.0
        self.vy += sep[1] * 1.5 + ali[1] * 1.0 + coh[1] * 1.0

        # Limit speed
        speed = math.sqrt(self.vx**2 + self.vy**2)
        if speed > self.max_speed:
            self.vx = (self.vx / speed) * self.max_speed
            self.vy = (self.vy / speed) * self.max_speed

        # Update position with wraparound
        self.x = (self.x + self.vx) % world_size
        self.y = (self.y + self.vy) % world_size


def measure_flock_cohesion(flock: list) -> float:
    """Measure how tightly the flock is grouped."""
    cx = sum(b.x for b in flock) / len(flock)
    cy = sum(b.y for b in flock) / len(flock)
    avg_dist = sum(math.sqrt((b.x-cx)**2 + (b.y-cy)**2) for b in flock) / len(flock)
    return round(avg_dist, 2)


def measure_alignment(flock: list) -> float:
    """Measure how aligned the flock headings are (0=chaos, 1=perfect alignment)."""
    avg_vx = sum(b.vx for b in flock) / len(flock)
    avg_vy = sum(b.vy for b in flock) / len(flock)
    avg_speed = math.sqrt(avg_vx**2 + avg_vy**2)
    individual_speeds = [math.sqrt(b.vx**2 + b.vy**2) for b in flock]
    avg_individual = sum(individual_speeds) / len(individual_speeds)
    return round(avg_speed / max(avg_individual, 0.01), 3)


if __name__ == "__main__":
    print("=== Boids Flocking Simulation ===\n")

    world_size = 200
    num_boids = 30
    steps = 100

    flock = [Boid(random.uniform(0, world_size), random.uniform(0, world_size)) for _ in range(num_boids)]

    print(f"{'Step':>4} | {'Cohesion':>10} | {'Alignment':>10}")
    print("-" * 32)

    for step in range(steps):
        for boid in flock:
            boid.update(flock, world_size)

        if step % 10 == 0:
            cohesion = measure_flock_cohesion(flock)
            alignment = measure_alignment(flock)
            print(f"{step:>4} | {cohesion:>10} | {alignment:>10}")

    print(f"\nFinal cohesion: {measure_flock_cohesion(flock)}")
    print(f"Final alignment: {measure_alignment(flock)}")
    print("(Lower cohesion = tighter group, Higher alignment = more coordinated)")
