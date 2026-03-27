"""
Example 3: Epidemic SIR Simulation
====================================
Agent-based SIR (Susceptible-Infected-Recovered) model.
Agents move on a grid and can infect nearby susceptible agents.

Run: python examples/03_epidemic_sir.py
"""

import random


class Person:
    """An agent in the SIR model."""

    SUSCEPTIBLE = "S"
    INFECTED = "I"
    RECOVERED = "R"

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.state = self.SUSCEPTIBLE
        self.days_infected = 0

    def move(self, grid_size: int):
        dx, dy = random.choice([(0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)])
        self.x = (self.x + dx) % grid_size
        self.y = (self.y + dy) % grid_size

    def infect(self):
        if self.state == self.SUSCEPTIBLE:
            self.state = self.INFECTED
            self.days_infected = 0

    def update(self, recovery_time: int = 14):
        if self.state == self.INFECTED:
            self.days_infected += 1
            if self.days_infected >= recovery_time:
                self.state = self.RECOVERED


def count_states(population: list) -> dict:
    counts = {"S": 0, "I": 0, "R": 0}
    for p in population:
        counts[p.state] += 1
    return counts


def run_epidemic(
    grid_size: int = 50,
    pop_size: int = 500,
    initial_infected: int = 5,
    infection_radius: int = 2,
    infection_prob: float = 0.3,
    recovery_time: int = 14,
    days: int = 100,
):
    # Initialize population
    population = [
        Person(random.randint(0, grid_size - 1), random.randint(0, grid_size - 1))
        for _ in range(pop_size)
    ]

    # Infect initial agents
    for i in range(initial_infected):
        population[i].infect()

    print(f"{'Day':>4} | {'S':>5} | {'I':>5} | {'R':>5} | {'Bar'}")
    print("-" * 50)

    for day in range(days):
        # Move all agents
        for p in population:
            p.move(grid_size)

        # Infection spread
        infected = [p for p in population if p.state == Person.INFECTED]
        susceptible = [p for p in population if p.state == Person.SUSCEPTIBLE]

        for inf in infected:
            for sus in susceptible:
                if abs(inf.x - sus.x) <= infection_radius and abs(inf.y - sus.y) <= infection_radius:
                    if random.random() < infection_prob:
                        sus.infect()

        # Update (recovery)
        for p in population:
            p.update(recovery_time)

        counts = count_states(population)

        if day % 5 == 0:
            bar_i = "█" * (counts["I"] // 5)
            print(f"{day:>4} | {counts['S']:>5} | {counts['I']:>5} | {counts['R']:>5} | {bar_i}")

        if counts["I"] == 0:
            print(f"\n  Epidemic ended on day {day}!")
            break

    final = count_states(population)
    print(f"\nFinal: S={final['S']}, I={final['I']}, R={final['R']}")
    print(f"Total infected: {final['R']} ({final['R']/pop_size*100:.1f}% of population)")


if __name__ == "__main__":
    print("=== SIR Epidemic Simulation ===\n")
    run_epidemic()
