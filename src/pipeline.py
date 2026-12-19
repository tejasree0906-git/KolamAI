import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter

from detect_dots import detect_dots
from build_graph import build_graph, RES
from trace_path import order_all_roads, build_strands, save_path_data
from animate_path import load_path_data, make_animation


def run_pipeline(path, speed=5, *, render_gif=True):
    """One picture in, results out. Raises ValueError when something is wrong."""

    name = os.path.basename(path)
    stem = os.path.splitext(name)[0]

    n_dots = detect_dots(path)

    if n_dots == 0:
        raise ValueError("I could not find any dots in this picture.")

    result = build_graph(name)

    if result is None:
        raise ValueError("I could not find a line pattern in this picture.")

    G, slab, jlab = result

    loose = [n for n in G.nodes if G.degree(n) % 2 == 1]

    if loose:
        raise ValueError(
            "This picture is too blurry, or it has a stray mark. "
            "I found a loose line end, so I cannot trace it safely. "
            "Please try a sharper picture."
        )

    roads = order_all_roads(G, slab)
    strands, report = build_strands(G, roads)

    if not strands:
        raise ValueError("I could not trace a drawing path in this picture.")

    if not all(r[1] for r in report):
        raise ValueError(
            "I could not draw this pattern as closed loops. "
            "Please try a sharper picture."
        )

    marks = [
        d["pos"]
        for n, d in G.nodes(data=True)
        if n.startswith("J")
    ]

    save_path_data(name, slab.shape, strands, marks)

    gif = None

    if render_gif:
        data = load_path_data(stem)
        fig, anim, n_frames = make_animation(data, speed=speed)
        gif = os.path.join(RES, "anim_" + stem + ".gif")

        try:
            anim.save(gif, writer=PillowWriter(fps=25))
        finally:
            plt.close(fig)

    return {
        "dots_img": os.path.join(RES, name),
        "skel_img": os.path.join(RES, "skel_" + name),
        "gif": gif,
        "n_dots": n_dots,
        "n_strands": len(strands),
        "all_closed": all(r[1] for r in report),
        "n_nodes": G.number_of_nodes(),
        "n_edges": G.number_of_edges(),
        "n_junctions": sum(1 for n in G if n.startswith("J")),
        "n_endpoints": sum(1 for n in G if n.startswith("E")),
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python src/pipeline.py data/real/k03.png")

    out = run_pipeline(sys.argv[1])

    print(
        "dots:", out["n_dots"],
        "| strands:", out["n_strands"],
        "| nodes:", out["n_nodes"],
        "| edges:", out["n_edges"],
        "| all closed:", out["all_closed"]
    )

    print("saved:", out["gif"])