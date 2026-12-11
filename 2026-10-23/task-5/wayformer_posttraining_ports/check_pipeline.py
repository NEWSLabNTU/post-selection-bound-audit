"""Exercise the public CLI using generated history, predictions and scores only."""
import json
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile

import numpy as np

from run_ports import ROOT, HERE, json_write, run, l_layers
from wf_compat import sha256_file
from wfledger.history import build_window, save_cache
from wfledger.ledger import Ledger, write_ledger
from wfledger.preflight import l_strata
from wfledger.scoring import score_ledger
from run_secondary import additivity, transfer, cross_additivity

sys.path.insert(0, str(ROOT / 'cl471_wayformer_training/cl787_stage_a'))
from test_stage_a import fixture_inputs


class Predictions:
    identity = dict(model='Wayformer', epoch=150, precision='float32/highest', deterministic=True,
                    checkpoint_sha256='1' * 64, config_sha256='2' * 64, source_sha256='3' * 64)

    def forward(self, batch):
        x = batch['obj_trajs'][:, :, 20, 0].sum(axis=1) / 1000
        n = len(x)
        trajectory = np.zeros((n, 6, 60, 5), np.float32)
        trajectory[..., 0] = x[:, None, None] + np.arange(6)[None, :, None] / 100
        probabilities = np.tile(np.array([.5, .2, .1, .08, .07, .05], np.float32), (n, 1))
        return trajectory, probabilities, np.zeros(n, np.int16)


def main():
    with tempfile.TemporaryDirectory(prefix='wf_ports_') as temporary:
        root = Path(temporary)
        windows = []
        for i, outside in enumerate((0, 1, 2, 32, 33, 3)):
            args = list(fixture_inputs(f'synthetic-{i}', 31 if outside else 2, outside,
                                       'filled' if i == 0 else 'original'))
            args[2] = f'day-{i % 2}'
            # Both beneficial and harmful swaps are needed for the registered H/W tables.
            for j, (name, obj) in enumerate(args[-1].items()):
                if name.startswith('outside'):
                    obj['obj_trajs'][:, 0] = -30 + j / 10 if j % 2 else 60 + j / 10
                    obj['obj_trajs_mask'][:] = True
            windows.append(build_window(*args))
        cache = root / 'cache'
        cache_sha = save_cache(cache, windows, {k: 'a' * 64 for k in
                               ('h5_sha256', 'window_manifest_sha256', 'projection_sha256', 'source_sha256')})
        ledger_path = root / 'ledger'
        ledger_sha = write_ledger(cache, ledger_path, Predictions(), 'formal', expected_cache_sha256=cache_sha)
        ledger = Ledger(ledger_path, ledger_sha)
        scores = root / 'scores'
        score_ledger(ledger, scores, lambda wid: np.zeros((30, 2), np.float64))
        city_path, strata_path, scale_path = (root / name for name in ('cities.json', 'strata.json', 'scale.json'))
        json_write(city_path, {'day-0': 'boston', 'day-1': 'boston'})
        json_write(strata_path, dict(cache_sha256=cache_sha, **l_strata([len(w.candidate_ids) for w in windows])))
        json_write(scale_path, dict(seed=20261006, reading='self', S0_top1_day_equal_mm=400,
                                   provenance='synthetic baseline fixture'))
        config = dict(seed=20261006, ledger=str(ledger_path), ledger_sha256=ledger_sha,
                      cache=str(cache), cache_sha256=cache_sha, scores=str(scores),
                      receipt_sha256=sha256_file(scores / 'RECEIPT.json'),
                      city_map=str(city_path), city_map_sha256=sha256_file(city_path),
                      strata=str(strata_path), strata_sha256=sha256_file(strata_path),
                      scale=str(scale_path), scale_sha256=sha256_file(scale_path))
        config_path = root / 'config.json'
        json_write(config_path, config)
        command = [sys.executable, '-B', str(HERE / 'run_ports.py'), '--config', str(config_path),
                   '--config-sha256', sha256_file(config_path), '--out', str(root / 'out')]
        result = subprocess.run(command, text=True, capture_output=True)
        print(result.stdout)
        print(result.stderr)
        if result.returncode:
            raise SystemExit(result.returncode)
        status = json.loads((root / 'out/STATUS.json').read_text())
        assert all(status[f'CL{n}'] == 'passed' for n in (152, 155, 158, 160))
        no_scale = dict(config)
        del no_scale['scale']
        del no_scale['scale_sha256']
        partial = run(no_scale, root / 'description_only')
        assert partial['CL152'] == 'passed' and partial['pending']
        assert not (root / 'description_only/CL155').exists()
        repeated = l_layers([2.5, 2.5])
        assert repeated[2][1] > repeated[2][2]
        def binding(path):
            return dict(directory=str(path), sha256=sha256_file(path / 'OUTPUTS.json'))
        additivity({'source': binding(root / 'out')}, root / 'additivity')
        # A second synthetic system shares the fixed generated input support.
        config['seed'] = 20261007
        json_write(scale_path, dict(seed=20261007, reading='main', S0_top1_day_equal_mm=400,
                                   provenance='synthetic baseline fixture'))
        config['scale_sha256'] = sha256_file(scale_path)
        json_write(config_path, config)
        command[command.index('--config-sha256') + 1] = sha256_file(config_path)
        command[-1] = str(root / 'out2')
        subprocess.run(command, check=True)
        additivity({'source': binding(root / 'out2')}, root / 'additivity2')
        pair = dict(left=binding(root / 'out'), right=binding(root / 'out2'),
                    scale=str(scale_path), scale_sha256=sha256_file(scale_path))
        transfer(pair, root / 'transfer')
        cross_additivity(dict(pair, additivity_left=binding(root / 'additivity'),
                              additivity_right=binding(root / 'additivity2'),
                              transfer=binding(root / 'transfer')), root / 'cross_additivity')
        status.update(CL168='passed', CL172='passed', CL176='passed')
        files = [str(path.relative_to(root / 'out')) for path in sorted((root / 'out').rglob('*')) if path.is_file()]
        json_write(HERE / 'SYNTHETIC_CHECK.json', dict(status='PASS', entries=status, outputs=files,
                                                     fixture_windows=len(windows), missing_scale='CL152 delivered; posthoc pending',
                                                     repeated_L_cuts='empty middle layer preserved'))
        for name in ('out', 'additivity', 'transfer', 'cross_additivity'):
            shutil.copytree(root / name, HERE / 'synthetic_outputs' / name, dirs_exist_ok=True)
        print('PASS: synthetic CL152/155/158/160/168/172/176 outputs and missing-scale branch')


if __name__ == '__main__':
    main()
