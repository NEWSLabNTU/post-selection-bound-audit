"""Export an already existing in-memory rows list; never imports/runs training code."""
import argparse
from pathlib import Path
from analyze_coverage import dump, pair_rows, SEEDS


def export_rows(rows, path, seeds=SEEDS, n_scenes=100, n_folds=5):
    pair_rows(rows, seeds, n_scenes, n_folds, eps=1e-5)
    path = Path(path)
    if path.exists():
        raise FileExistsError('Preserve existing rows: ' + str(path))
    dump(path, {'rows': rows, 'seeds': seeds, 'source': 'existing in-memory evaluation rows'})
    return path


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.parse_args()
    p.exit(2, 'Use export_rows(rows, path) in the ORIGINAL still-live Python session.\n'
              'An exited process or summary alone cannot recover rows. Do not import run_coverage_multiseed_v3.py: it trains on import.\n')
