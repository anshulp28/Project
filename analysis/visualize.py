"""Plot one example robot path per sensor-range condition.

Re-runs a single trial per condition (same seeds as the experiment) and saves
figures/example_trajectories.png. Pass a trial number to pick which trial in
each condition to show: python analysis/visualize.py 7
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

from src import config  # noqa: E402
from src.obstacles import make_obstacles  # noqa: E402
from src.simulator import run_trial  # noqa: E402

OUTPUT = config.FIGURES_DIR / "example_trajectories.png"


def main():
    nth = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    obstacles = make_obstacles()

    fig, axes = plt.subplots(1, len(config.CONDITIONS), figsize=(13, 4.5),
                             facecolor="white")
    for cond_index, (name, rng) in enumerate(config.CONDITIONS):
        # trial ids run 1-100 (short), 101-200 (medium), 201-300 (long)
        trial_id = cond_index * config.TRIALS_PER_CONDITION + nth
        row = run_trial(trial_id, cond_index, record_path=True)
        xs, ys = zip(*row["path"])

        ax = axes[cond_index]
        for ob in obstacles:
            ax.add_patch(Circle((ob.x, ob.y), ob.radius, color="#999999"))
        ax.add_patch(Circle((config.GOAL_X, config.GOAL_Y), config.GOAL_RADIUS,
                            color="#59A14F", alpha=0.5))
        ax.plot(xs, ys, color="#4C78A8", linewidth=1.2)
        ax.plot(xs[0], ys[0], "o", color="black", markersize=4)
        ax.set_xlim(0, config.ARENA_SIZE)
        ax.set_ylim(0, config.ARENA_SIZE)
        ax.set_aspect("equal")
        ax.set_title(f"{name.capitalize()} ({rng} m): "
                     f"{row['collisions']} collisions, "
                     f"{'goal' if row['reached_goal'] else 'timeout'}",
                     fontsize=10)
        ax.spines[["top", "right"]].set_visible(False)

    fig.tight_layout()
    config.FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=200)
    plt.close(fig)
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    main()
