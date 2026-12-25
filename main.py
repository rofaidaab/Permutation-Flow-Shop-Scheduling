import gurobipy as gp

from utils import completion, cmax
from milp import milp
from bounds import bornes
from heuristics import neh, recuit
from visualization import gantt
from experiments import run_experiments


EXEMPLE = [
    [3, 4, 2],
    [2, 1, 5],
    [4, 3, 1],
    [1, 5, 3]
]


def main():

    print("=== FLOW SHOP OPTIMIZATION ===")

    # Lower bounds
    print("\nLower bounds:", bornes(EXEMPLE))

    # NEH
    neh_seq = neh(EXEMPLE)

    print("\nNEH sequence:", [j+1 for j in neh_seq])
    print("NEH Cmax:", cmax(neh_seq, EXEMPLE))

    # Simulated annealing
    sa_seq = recuit(EXEMPLE)

    print("\nSA sequence:", [j+1 for j in sa_seq])
    print("SA Cmax:", cmax(sa_seq, EXEMPLE))

    # MILP
    try:

        obj, lb, gap, t, opt, seq = milp(EXEMPLE)

        print("\nMILP sequence:", [j+1 for j in seq])
        print("MILP Cmax:", obj)
        print("Gurobi lower bound:", lb)
        print("Gap:", gap * 100, "%")
        print("Execution time:", t)
        print("Optimal:", opt)

        print("Completion table:", completion(seq, EXEMPLE))

        gantt(
            seq,
            EXEMPLE,
            "results/gantt_exemple.png"
        )

    except (gp.GurobiError, RuntimeError) as e:

        print("MILP unavailable:", e)

        gantt(
            sa_seq,
            EXEMPLE,
            "results/gantt_exemple.png"
        )

    # Run performance experiments
    print("\n=== EXPERIMENTS ===")

    run_experiments()


if __name__ == "__main__":
    main()