"""
Example 1: Predator-Prey Simulation
=====================================
Classic Lotka-Volterra dynamics with agents on a grid.
Wolves eat sheep, sheep eat grass, grass regrows. Watch populations rise and fall.

Run: python examples/01_predator_prey.py
"""

import random


class Creature:
    def __init__(self, x: int, y: int, energy: int):
        self.x = x
        self.y = y
        self.energy = energy
        self.alive = True

    def move(self, grid_size: int):
        dx, dy = random.choice([(0, 1), (0, -1), (1, 0), (-1, 0)])
        self.x = (self.x + dx) % grid_size
        self.y = (self.y + dy) % grid_size
        self.energy -= 1
        if self.energy <= 0:
            self.alive = False


class Sheep(Creature):
    def __init__(self, x, y):
        super().__init__(x, y, energy=8)

    def eat_grass(self, grass_grid):
        if grass_grid[self.y][self.x]:
            grass_grid[self.y][self.x] = False
            self.energy += 4

    def reproduce(self) -> "Sheep":
        if self.energy > 10 and random.random() < 0.3:
            self.energy //= 2
            return Sheep(self.x, self.y)
        return None


class Wolf(Creature):
    def __init__(self, x, y):
        super().__init__(x, y, energy=15)

    def hunt(self, sheep_list: list):
        for sheep in sheep_list:
            if sheep.alive and sheep.x == self.x and sheep.y == self.y:
                sheep.alive = False
                self.energy += 10
                return True
        return False

    def reproduce(self) -> "Wolf":
        if self.energy > 20 and random.random() < 0.2:
            self.energy //= 2
            return Wolf(self.x, self.y)
        return None


def run_simulation(grid_size=20, num_sheep=80, num_wolves=20, steps=100):
    # Initialize
    grass = [[random.random() < 0.5 for _ in range(grid_size)] for _ in range(grid_size)]
    sheep = [Sheep(random.randint(0, grid_size-1), random.randint(0, grid_size-1)) for _ in range(num_sheep)]
    wolves = [Wolf(random.randint(0, grid_size-1), random.randint(0, grid_size-1)) for _ in range(num_wolves)]

    print(f"{'Step':>4} | {'Sheep':>6} | {'Wolves':>6} | {'Grass':>6}")
    print("-" * 35)

    for step in range(steps):
        # Sheep act
        new_sheep = []
        for s in sheep:
            if not s.alive:
                continue
            s.move(grid_size)
            if s.alive:
                s.eat_grass(grass)
                baby = s.reproduce()
                if baby:
                    new_sheep.append(baby)
        sheep = [s for s in sheep if s.alive] + new_sheep

        # Wolves act
        new_wolves = []
        for w in wolves:
            if not w.alive:
                continue
            w.move(grid_size)
            if w.alive:
                w.hunt(sheep)
                baby = w.reproduce()
                if baby:
                    new_wolves.append(baby)
        wolves = [w for w in wolves if w.alive] + new_wolves
        sheep = [s for s in sheep if s.alive]

        # Regrow grass
        for y in range(grid_size):
            for x in range(grid_size):
                if not grass[y][x] and random.random() < 0.05:
                    grass[y][x] = True

        grass_count = sum(cell for row in grass for cell in row)

        if step % 10 == 0:
            print(f"{step:>4} | {len(sheep):>6} | {len(wolves):>6} | {grass_count:>6}")

        if len(sheep) == 0 or len(wolves) == 0:
            print(f"\n  Simulation ended at step {step}")
            if len(wolves) == 0:
                print("  Wolves went extinct!")
            if len(sheep) == 0:
                print("  Sheep went extinct!")
            break

    print(f"\nFinal: {len(sheep)} sheep, {len(wolves)} wolves")


if __name__ == "__main__":
    print("=== Predator-Prey Simulation ===\n")
    run_simulation()
