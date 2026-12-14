"""Run all 300 trials (100 per sensor-range condition) and write
data/results.csv."""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import config  # noqa: E402
from src.logger import TrialLogger  # noqa: E402
from src.simulator import run_trial  # noqa: E402


def main():
    start = time.time()
    trial_id = 0
    totals = {}

    with TrialLogger() as logger:
        for cond_index, (name, sensor_range) in enumerate(config.CONDITIONS):
            collisions = []
            reached = 0
            print(f"Condition '{name}' (sensor range {sensor_range} m)")
            for i in range(1, config.TRIALS_PER_CONDITION + 1):
                trial_id += 1
                row = run_trial(trial_id, cond_index)
                logger.log(row)
                collisions.append(row["collisions"])
                reached += row["reached_goal"]
                if i % 10 == 0:
                    print(f"  {i}/{config.TRIALS_PER_CONDITION} trials done")
            totals[name] = (sum(collisions) / len(collisions), reached)

    elapsed = time.time() - start
    print("\nFinal summary")
    print("-------------")
    for name, (mean_collisions, reached) in totals.items():
        print(f"{name:>7}: mean collisions = {mean_collisions:.2f}, "
              f"reached goal = {reached}/{config.TRIALS_PER_CONDITION}")
    print(f"\n{trial_id} trials written to {config.RESULTS_CSV}")
    print(f"Elapsed: {elapsed:.1f} s")


if __name__ == "__main__":
    main()
