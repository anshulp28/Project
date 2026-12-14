"""CSV logger that writes each trial row as soon as it completes."""

import csv

from src import config


class TrialLogger:
    def __init__(self, path=config.RESULTS_CSV):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._file = None
        self._writer = None

    def __enter__(self):
        # Overwrite any old results so every run starts from a clean file.
        self._file = open(self.path, "w", newline="")
        self._writer = csv.DictWriter(self._file, fieldnames=config.CSV_COLUMNS,
                                      extrasaction="ignore")
        self._writer.writeheader()
        self._file.flush()
        return self

    def log(self, row):
        self._writer.writerow(row)
        self._file.flush()

    def __exit__(self, exc_type, exc, tb):
        if self._file:
            self._file.close()
        return False
