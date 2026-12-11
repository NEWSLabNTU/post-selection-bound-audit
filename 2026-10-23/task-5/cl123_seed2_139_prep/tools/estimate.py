"""CL123 W8 【估计】: epoch and 100-epoch times per D2 option from the measured numbers.  Every output is an estimate that assumes root 0001
is representative of all 20 roots (5,515 steps per epoch, 705,832 samples).  python -B tools/estimate.py [B2_RESULT_JSON ...] -> JSON on stdout
B1 gives a data-bound figure (samples per second of reading alone, 4 processes); B2, when present, gives the measured mean step time
(data wait + compute, first 3 steps left out)."""
import json
import re
import sys

STEPS, SAMPLES, EPOCHS = 5515, 705832, 100
B1 = 'evidence/b1_bench_stdout.txt'
REF = {'seed1_243 (CL121 PROMPT quote: wait 0.594 + compute 0.381 s/batch)': 0.594 + 0.381,
       '241_nvme (CL121 measured: wait 0.0291 + compute 0.1218 s/batch)': 0.0291 + 0.1218}


def b1():
    line = [l for l in open(B1, encoding='utf-8') if l.startswith('RESULT_JSON ')][0]
    return json.loads(line[len('RESULT_JSON '):])['modes']


def row(step_s):
    epoch = STEPS * step_s
    return {'step_s': round(step_s, 4), 'epoch_h': round(epoch / 3600, 2), 'epochs100_h': round(epoch * EPOCHS / 3600, 1), 'epochs100_days': round(epoch * EPOCHS / 86400, 2)}


def main(paths):
    out = {'assumption': 'root 0001 is representative; 5,515 steps per epoch; 100 epochs', 'reference': {k: row(v) for k, v in REF.items()}}
    m = b1()
    out['b1_data_bound'] = {'A_shared_order (seq_4proc %.1f samples/s)' % m['seq_4proc']['samples_per_s']: row(128 / m['seq_4proc']['samples_per_s']),
                            'B_own_order (rand_4proc %.1f samples/s)' % m['rand_4proc']['samples_per_s']: row(128 / m['rand_4proc']['samples_per_s'])}
    runs = {}
    for p in paths:
        for line in open(p, encoding='utf-8', errors='replace'):
            if line.startswith('RESULT_JSON '):
                r = json.loads(line[len('RESULT_JSON '):])
                runs.setdefault(r['order'], []).append(r)
    for order, rs in runs.items():
        ok = [r for r in rs if 'step_s_mean_excl_first3' in r]
        if ok:
            step = sum(r['step_s_mean_excl_first3'] for r in ok) / len(ok)
            out.setdefault('b2_measured', {})['%s (mean of %d runs)' % (order, len(ok))] = dict(row(step), data_wait_mean_s=[r['data_wait_mean_s'] for r in ok],
                                                                                                  compute_mean_s=[r['compute_mean_s'] for r in ok], data_wait_share=[r['data_wait_share'] for r in ok])
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == '__main__':
    main(sys.argv[1:])
