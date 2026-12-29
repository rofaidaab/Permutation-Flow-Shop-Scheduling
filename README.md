# Permutation Flow Shop Scheduling

A Python implementation of the Permutation Flow Shop Scheduling Problem (PFSP) for minimizing the makespan (Cmax) using exact and approximate optimization methods.

## Features

- MILP optimization using Gurobi and CPLEX
- NEH heuristic and Simulated Annealing
- Lower bound computation (LB1, LB2, LB3)
- Computational experiments and performance comparison
- CSV results export
- Gantt chart visualization

## Project Structure

| File | Description |
|---|---|
| `main.py` | Main entry point |
| `utils.py` | Instance generation and makespan calculation |
| `bounds.py` | Lower bound computation |
| `heuristics.py` | NEH and Simulated Annealing |
| `milp.py` | Gurobi implementation |
| `milp_cplex.py` | CPLEX implementation |
| `experiments.py` | Computational experiments |
| `visualization.py` | Gantt chart generation |
| `requirements.txt` | Project dependencies |
| `results/` | Experimental outputs |

## Installation

Clone the repository and open a terminal in the project directory.

Install all required dependencies:

```bash
pip install -r requirements.txt
```

Valid Gurobi and CPLEX licenses or supported restricted editions are required for exact optimization.

## Usage

Run the main program:

```bash
python main.py
```

Run the comparative experiments:

```bash
python experiments.py
```

Experimental results are automatically saved to:

```text
results/experiments.csv
```

To customize the experiments, modify the number of jobs and machines in `experiments.py`.

## Technologies

- Python
- Gurobi Optimizer
- IBM ILOG CPLEX
- DOcplex
- Matplotlib