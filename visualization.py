import csv
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

from utils import completion, cmax

def gantt(seq, p, fichier):

    table = completion(seq, p)

    fig, ax = plt.subplots(figsize=(10, 3))

    for k, j in enumerate(seq):

        for i in range(len(p[0])):

            d = table[k][i] - p[j][i]

            ax.barh(
                i,
                p[j][i],
                left=d,
                color=plt.cm.tab10(j % 10),
                edgecolor="black"
            )

            ax.text(
                d + p[j][i] / 2,
                i,
                f"J{j + 1}",
                ha="center",
                va="center"
            )

    ax.set_yticks(range(len(p[0])))

    ax.set_yticklabels([
        f"M{i + 1}" for i in range(len(p[0]))
    ])

    ax.invert_yaxis()
    ax.set_xlabel("Time")
    ax.set_title(f"Gantt chart - Cmax = {cmax(seq, p)}")

    Path(fichier).parent.mkdir(parents=True, exist_ok=True)

    fig.tight_layout()
    fig.savefig(fichier, dpi=150)
    plt.close(fig)

def plot_results(fichier="results/experiments.csv"):

    # Read experimental results
    with open(fichier, newline="", encoding="utf-8") as file:
        data = list(csv.DictReader(file))

    # Number of jobs
    n = [int(row["Jobs"]) for row in data]

    # Convert CSV values to numbers
    def values(column):
        return [
            float(row[column])
            if row[column] != ""
            else float("nan")
            for row in data
        ]

    # Create output directory
    Path("results").mkdir(exist_ok=True)

    # 1. Cmax comparison
    plt.figure(figsize=(9, 5))

    plt.plot(n, values("MILP"), "o-", label="Gurobi")
    plt.plot(n, values("CPLEX"), "s-", label="CPLEX")
    plt.plot(n, values("NEH"), "^-", label="NEH")
    plt.plot(n, values("SA"), "d-", label="RS")

    plt.xlabel("Number of jobs")
    plt.ylabel("Cmax")
    plt.title("Comparison of makespan")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/cmax_comparison.png", dpi=150)
    plt.close()

    # 2. Execution time comparison
    plt.figure(figsize=(9, 5))

    plt.plot(n, values("MILP_Time"), "o-", label="Gurobi")
    plt.plot(n, values("CPLEX_Time"), "s-", label="CPLEX")
    plt.plot(n, values("NEH_Time"), "^-", label="NEH")
    plt.plot(n, values("SA_Time"), "d-", label="RS")

    plt.xlabel("Number of jobs")
    plt.ylabel("Execution time (s)")
    plt.title("Comparison of execution time")
    plt.yscale("log")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/time_comparison.png", dpi=150)
    plt.close()

    # 3. Optimality GAP comparison
    plt.figure(figsize=(9, 5))

    plt.plot(
        n,
        [100 * g for g in values("Gap")],
        "o-",
        label="Gurobi"
    )

    plt.plot(
        n,
        [100 * g for g in values("CPLEX_Gap")],
        "s-",
        label="CPLEX"
    )

    plt.xlabel("Number of jobs")
    plt.ylabel("Optimality GAP (%)")
    plt.title("Comparison of optimality gaps")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/gap_comparison.png", dpi=150)
    plt.close()

    # 4. Lower bounds comparison
    plt.figure(figsize=(9, 5))

    plt.plot(n, values("LB1"), "o-", label="LB1")
    plt.plot(n, values("LB2"), "s-", label="LB2")
    plt.plot(n, values("LB3"), "^-", label="LB3")

    plt.plot(
        n, values("Gurobi_LB"),
        "d--", label="Gurobi LB"
    )

    plt.plot(
        n, values("CPLEX_LB"),
        "x--", label="CPLEX LB"
    )

    plt.xlabel("Number of jobs")
    plt.ylabel("Lower bound")
    plt.title("Comparison of lower bounds")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("results/bounds_comparison.png", dpi=150)
    plt.close()

    print("All comparison graphs generated.")


if __name__ == "__main__":
    plot_results()
