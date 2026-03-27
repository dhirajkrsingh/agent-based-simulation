# Agent-Based Simulation

> **Build and run agent-based models (ABM) to simulate complex systems and emergent behavior.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://python.org)

## What is Agent-Based Simulation?

Agent-based modeling simulates the actions and interactions of autonomous agents to understand how complex system-level patterns emerge from simple individual rules. Used in economics, epidemiology, ecology, traffic, and social sciences.

## Topics Covered

| Topic | Description |
|-------|-------------|
| **Predator-Prey** | Classic population dynamics simulation |
| **Flocking (Boids)** | Emergent group behavior from 3 simple rules |
| **Epidemic Spread** | SIR model with agent interactions |

## Examples

| File | Description |
|------|-------------|
| [`examples/01_predator_prey.py`](examples/01_predator_prey.py) | Wolves and sheep population dynamics |
| [`examples/02_boids_flocking.py`](examples/02_boids_flocking.py) | Reynolds' flocking algorithm |
| [`examples/03_epidemic_sir.py`](examples/03_epidemic_sir.py) | Disease spread in a population |

## Best Practices

1. **Start simple** — Begin with minimal agent rules, add complexity incrementally
2. **Validate against real data** — Calibrate parameters with known outcomes
3. **Run multiple simulations** — Stochastic models need ensemble runs
4. **Separate model from visualization** — Keep logic pure, add visuals later
5. **Profile performance** — ABMs can be computationally expensive at scale

## Getting Started

```bash
git clone https://github.com/dhirajkrsingh/agent-based-simulation.git
cd agent-based-simulation
python examples/01_predator_prey.py
```

## References

| Resource | Description |
|----------|-------------|
| [projectmesa/mesa](https://github.com/projectmesa/mesa) | Python agent-based modeling framework |
| [NetLogo](https://ccl.northwestern.edu/netlogo/) | Classic ABM environment |
| [Schelling Segregation Model](https://en.wikipedia.org/wiki/Schelling%27s_model_of_segregation) | Foundational ABM example |
| [Reynolds' Boids](https://www.red3d.com/cwr/boids/) | Original flocking algorithm |

---

## Author

Dhiraj Singh

## Usage Notice

This repository is shared publicly for learning and reference.
It is made available for everyone through [VAIU Research Lab](https://vaiu.ai/Research_Lab).
For reuse, redistribution, adaptation, or collaboration, contact Dhiraj Singh / [VAIU Research Lab](https://vaiu.ai/Research_Lab).
