#testing the algorithms with different problem sizes and comparing their results
import time
import csv

from pathlib import Path

import gurobipy as gp

from utils import instance, cmax
from milp import milp
from bounds import bornes
from heuristics import neh, recuit


def run_experiments():

    sizes = (5, 8, 10, 12, 15, 20, 25, 30, 40)

    m = 5

    results = []

    print(
        "\n n  m | MILP  LB_grb  gap%  temps(s) "
        "| LB1  LB2  LB3 | NEH  RS  t_NEH  t_RS"
    )

    for n in sizes:

        # Generate an instance
        p = instance(n, m)

        # NEH
        start = time.perf_counter()

        h = cmax(neh(p), p)

        th = time.perf_counter() - start

        # Simulated annealing
        start = time.perf_counter()

        s = cmax(recuit(p), p)

        ts = time.perf_counter() - start

        # Lower bounds
        l = bornes(p)

        # Default MILP results
        obj = lb = gap = t = None
        opt = False

        # Exact method
        try:

            obj, lb, gap, t, opt, _ = milp(p)

            res = (
                f"{obj:5d} "
                f"{lb:7.1f} "
                f"{100 * gap:5.1f} "
                f"{t:9.2f}"
            )

        except (gp.GurobiError, RuntimeError) as e:

            res = f"MILP unavailable ({e})"

        # Display results
        print(
            f"{n:2d} {m:2d} | {res} | "
            f"{l[0]} {l[1]} {l[2]} | "
            f"{h} {s} {th:.4f} {ts:.2f}",
            flush=True
        )

        # Store results
        results.append([
            n, m,
            obj, lb, gap, t, opt,
            l[0], l[1], l[2],
            h, s, th, ts
        ])

    # Save results to CSV
    Path("results").mkdir(exist_ok=True)

    with open(
        "results/experiments.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Jobs",
            "Machines",
            "MILP",
            "Gurobi_LB",
            "Gap",
            "MILP_Time",
            "Optimal",
            "LB1",
            "LB2",
            "LB3",
            "NEH",
            "SA",
            "NEH_Time",
            "SA_Time"
        ])

        writer.writerows(results)

    return results