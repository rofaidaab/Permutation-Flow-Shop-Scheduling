# Permutation Flow Shop Scheduling

A Python implementation of the Permutation Flow Shop Scheduling Problem (PFSP), focusing on minimizing the makespan (Cmax) through exact optimization and heuristic approaches.

## Features

- Random instance generation
- Makespan and completion time calculation
- Lower and upper bounds
- Scheduling heuristics
- MILP optimization using Gurobi
- Computational experiments
- Performance analysis and visualization

## Project Structure

| File | Description |
|---|---|
| `main.py` | Main entry point |
| `bounds.py` | Scheduling bounds |
| `experiments.py` | Computational experiments |
| `gurobi.py` | Gurobi-related implementation |
| `heuristics.py` | Heuristic scheduling algorithms |
| `milp.py` | Mixed-integer linear programming |
| `utils.py` | Utility functions |
| `visualization.py` | Results visualization |
| `results/` | Experimental outputs |

## Installation

```bash
pip install -r requirements.txt
```

A valid Gurobi license is required to run the exact optimization method.

## Usage

```bash
python main.py
```

## Technologies

- Python
- Gurobi Optimizer
- Matplotlib

## Roadmap

- [x] Modular project structure
- [x] Gurobi integration
- [ ] CPLEX integration
- [ ] Gurobi vs. CPLEX performance comparison