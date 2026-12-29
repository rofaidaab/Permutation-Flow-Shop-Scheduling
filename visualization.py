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
                f"J{j+1}",
                ha="center",
                va="center"
            )

    ax.set_yticks(
        range(len(p[0])),
        [f"M{i+1}" for i in range(len(p[0]))]
    )

    ax.invert_yaxis()

    ax.set_xlabel("Time")
    ax.set_title(f"Cmax = {cmax(seq, p)}")

    # Create the output directory if necessary
    Path(fichier).parent.mkdir(
        parents=True,
        exist_ok=True
    )

    plt.tight_layout()
    plt.savefig(fichier, dpi=150)
    plt.close(fig)

