
from docplex.mp.model import Model #allows to create and solve mathematical programming models using CPLEX
from docplex.util.status import JobSolveStatus #allows to check whether the solution is optimal 

from utils import cmax


def milp_cplex(p, limit=60):

    n, m = len(p), len(p[0])
    J, I = range(n), range(m)

    # Create the mathematical model
    md = Model("Flow Shop CPLEX")

    md.parameters.timelimit = limit

    # Decision variables
    x = md.binary_var_matrix(n, n, name="x")
    C = md.continuous_var_matrix(n, m, lb=0, name="C")

    # Each job occupies exactly one position
    for j in J:
        md.add_constraint(
            md.sum(x[j, k] for k in J) == 1
        )

    # Each position contains exactly one job
    for k in J:
        md.add_constraint(
            md.sum(x[j, k] for j in J) == 1
        )

    # Scheduling constraints
    for k in J:
        for i in I:

            d = md.sum(
                p[j][i] * x[j, k] for j in J
            )

            md.add_constraint(
                C[k, i] >= d + (C[k-1, i] if k else 0)
            )

            if i:
                md.add_constraint(
                    C[k, i] >= C[k, i-1] + d
                )

    # Objective function
    md.minimize(C[n-1, m-1])

    # Solve the model
    solution = md.solve(log_output=False)

    # Check if a feasible solution exists
    if solution is None:
        md.end()
        raise RuntimeError("No feasible solution found.")

    # Retrieve the sequence
    seq = [
        next(j for j in J
             if solution.get_value(x[j, k]) > 0.5)
        for k in J
    ]

    details = md.solve_details

    result = (
        cmax(seq, p),
        details.best_bound,
        details.mip_relative_gap,
        details.time,
        md.get_solve_status() == JobSolveStatus.OPTIMAL_SOLUTION,
        seq
    )

    md.end()

    return result
