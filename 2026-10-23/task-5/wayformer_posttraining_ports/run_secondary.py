"""Bound score-only CL168, CL172 and CL176 entry points."""
import argparse
import json
from pathlib import Path

from run_ports import HERE, dependencies, json_write, module, publish_manifest, l_layers
from score_store import verified_bytes
from wf_compat import sha256_file


def delivery(binding):
    path = Path(binding['directory'])
    files = json.loads(verified_bytes(path / 'OUTPUTS.json', binding['sha256']))
    for relative, digest in files.items():
        verified_bytes(path / relative, digest)
    return path, json.loads((path / 'INPUTS.json').read_text(encoding='utf-8'))


def additivity(config, output):
    dependencies()
    source, source_config = delivery(config['source'])
    analysis = module(HERE / 'cl172_analysis_kernel.py', 'cl172_analysis_kernel')
    runner = module(HERE / 'cl172_run_kernel.py', 'cl172_run_kernel')
    strata = json.loads(verified_bytes(source_config['strata'], source_config['strata_sha256']))
    cuts = strata['cuts']

    def stratum(value):
        if value == 0:
            return 'L=0'
        if cuts is None:
            raise ValueError('positive L requires registered cuts')
        return 'L=low' if value <= cuts[0] else 'L=middle' if value <= cuts[1] else 'L=high'

    analysis.l_stratum = stratum
    analysis.SAMPLER_SHA = sha256_file(analysis.SM.__file__)
    output.mkdir(parents=True, exist_ok=False)
    code = runner.main(['--store', str(source / 'CL169/store.npz'), '--windows', str(source / 'CL152/window_quantities.csv'),
                        '--seed', str(source_config['seed']), '--out', str(output)])
    if code:
        raise ValueError(f'CL172 returned {code}')
    publish_manifest(output, config)


def transfer(config, output):
    left, lc = delivery(config['left'])
    right, rc = delivery(config['right'])
    scorer, stats, kernels = dependencies()
    kernel = module(HERE / 'cl168_kernel.py', 'wayformer_cl168')
    kernel.SEED_S, kernel.SEED_T = str(lc['seed']), str(rc['seed'])
    scale = json.loads(verified_bytes(config['scale'], config['scale_sha256']))
    if scale['reading'] != 'main' or scale['seed'] != 20261007:
        raise ValueError('CL168 requires the registered seed-07 main scale')
    kernel.M_MM = 0.01 * scale['S0_top1_day_equal_mm']
    kernel.classify.__defaults__ = (kernel.M_MM,)
    city = json.loads(verified_bytes(lc['city_map'], lc['city_map_sha256']))
    ws, wt = (kernel.read_windows(p / 'CL169/windows.csv') for p in (left, right))
    rows, checks = kernel.process(left / 'CL169/actions.csv', right / 'CL169/actions.csv', ws, wt)
    builder = kernel.build(rows, kernels[152], scorer, stats, city)
    targets = {}
    for seed, path in ((kernel.SEED_S, left), (kernel.SEED_T, right)):
        bands = json.loads((path / 'CL152/BANDS.json').read_text(encoding='utf-8'))
        targets[seed] = {'H': bands['1|H (oracle headroom)|Top-1 ADE|all']['theta_hat'],
                         'Hdel': bands['1|H^del (policy-legal deletion oracle)|Top-1 ADE|all']['theta_hat']}
    recon = kernel.reconcile(rows, builder, kernels[152], scorer, targets)
    if not recon['ok']:
        raise ValueError('CL168 independent transfer/self reconciliation failed')
    output.mkdir(parents=True, exist_ok=False)
    kernel.write_csv(output / 'window_cross.csv', rows, kernel.WINDOW_COLUMNS)
    for table, name in kernel.TABLE_FILES.items():
        kernel.write_csv(output / name, [r for r in builder.out if r['table'] == table], kernel.COLUMNS)
    json_write(output / 'RUN_CHECKS.json', dict(reconcile=recon, checks=checks, scale=scale))
    json_write(output / 'BANDS.json', builder.bands)
    publish_manifest(output, config)


def cross_additivity(config, output):
    left, lc = delivery(config['left'])
    right, rc = delivery(config['right'])
    bleft, _ = delivery(config['additivity_left'])
    bright, _ = delivery(config['additivity_right'])
    transferred, _ = delivery(config['transfer'])
    scorer, stats, kernels = dependencies()
    analysis = module(HERE / 'cl172_analysis_kernel.py', 'cl172_analysis_kernel')
    cross = module(HERE / 'cl176_kernel.py', 'wayformer_cl176')
    cross.SEED = {'2': str(lc['seed']), '3': str(rc['seed'])}
    strata = json.loads(verified_bytes(lc['strata'], lc['strata_sha256']))
    cross.STRATA = tuple((name, max(2, lo), hi if hi is not None else float('inf'))
                         for name, lo, hi in l_layers(strata['cuts'])[1:])
    city = json.loads(verified_bytes(lc['city_map'], lc['city_map_sha256']))
    ids_left, st_left = cross.load_store(left / 'CL169/store.npz')
    ids_right, st_right = cross.load_store(right / 'CL169/store.npz')
    wl, wr = (cross.read_csv(p / 'CL152/window_quantities.csv') for p in (left, right))
    if ids_left != ids_right or ids_left != [r['window_id'] for r in wl] or ids_right != [r['window_id'] for r in wr]:
        raise ValueError('CL176 store/window identity mismatch')
    b7 = {'2': cross.read_b7(bleft / f'PER_WINDOW_B7_{lc["seed"]}.csv'),
          '3': cross.read_b7(bright / f'PER_WINDOW_B7_{rc["seed"]}.csv')}
    rows, checks = cross.process(analysis, st_left, st_right, wl, wr, b7)
    builder = cross.build(rows, kernels[152], scorer, stats, city)
    targets = {}
    for row in cross.read_csv(transferred / 'T3_oracle_transfer.csv'):
        if row['stat'] != 'day-equal mean':
            continue
        for direction, source, destination in cross.DIRS:
            if row['direction'] != f'{cross.SEED[source]} -> {cross.SEED[destination]}':
                continue
            if row['item'].startswith('oracle-action transfer'):
                targets[direction] = float(row['value'])
            elif row['item'] == 'H-bar of the destination seed':
                targets[destination + destination] = float(row['value'])
    same = sum(int(r['same_a']) for r in cross.read_csv(transferred / 'window_cross.csv') if int(r['L_w']) >= 1)
    recon = cross.reconcile(rows, builder, checks, targets, targets=targets, same_target=same)
    output.mkdir(parents=True, exist_ok=False)
    json_write(output / 'RUN_CHECKS.json', dict(reconcile=recon, checks=checks))
    if not recon['ok']:
        raise ValueError('CL176 registered reconciliation failed')
    cross.write_csv(output / 'PER_WINDOW_CL176.csv', rows, cross.WINDOW_COLUMNS)
    for table, name in ((1, 'T1_effect_agreement.csv'), (2, 'T2_transfer_split.csv'), (3, 'T3_checks.csv')):
        cross.write_csv(output / name, [r for r in builder.out if r['table'] == table], cross.COLUMNS)
    json_write(output / 'BANDS.json', builder.bands)
    publish_manifest(output, config)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=('168', '172', '176'))
    parser.add_argument('--config', required=True)
    parser.add_argument('--config-sha256', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    config = json.loads(verified_bytes(args.config, args.config_sha256))
    {'168': transfer, '172': additivity, '176': cross_additivity}[args.stage](config, Path(args.out))


if __name__ == '__main__':
    main()
