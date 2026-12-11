"""T1-T4 acceptance read of one nuPlan throughput attempt, from the files fetched back to the PC (no shard payloads).

usage: python -B tools/accept_tp_r4.py RUN_DIR [LAUNCH_DIR LAUNCH_STDOUT LAUNCH_SCRIPT]
  RUN_DIR        fetched run_<A> (SUMMARY.json, EVENTS.jsonl, READBACK_TP.json, <segment>/{HEADER,LEDGER,SEGMENT_RESULT,BATCH_TIMES})
  LAUNCH_DIR     fetched launch_<A> (tp.rc, t_*_unix, release_*.csv, chain.sh, CHAIN_DONE.json)
  LAUNCH_STDOUT  saved wrapper output of launch_tp_<A>.sh (ADM06 lines, ADMISSION_PASS, the chain.sh sha256sum line)
  LAUNCH_SCRIPT  derived_r4/launch_tp_<A>.sh as sent (its CHAIN heredoc is compared with the server's chain.sh)
Without the launch arguments (local rehearsal runs) the T1.2 and T4 rows print NOT_APPLICABLE.
Each row prints observed vs expected and PASS/FAIL; the expected values and their origins are in EXPECT below.
r2 supersedes accept_tp.py (a101c0b7): a segment with no completed repetition gets T3 without the wall comparison
(its wall to the last completed write is None; the first version raised), and T2.id prints NOT_MEASURED when no
certificate repetition exists to compare with (the first version printed FAIL); a recorded False stays FAIL.
r4 supersedes accept_tp_r2.py (d9fa7dc7) for package r4 only: T1.4 expects 'highest' in all three places
(evaluation FP32 matmul precision; owner 12-07, records/OWNER_RULING_20261207_R3.txt). Nothing else changed.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

EXPECT = {  # value, origin
    'epoch': (40, 'dispatch 9b8671ff section 3: the run that completed its 40th epoch'),
    'run_id': ('bb2dada56e5546769cbf5c08950e2de9', 'a0002 RUN_LINEAGE checkpoint_complete rows (records ssh142_log 2172/2173)'),
    'formal_config_sha256': ('844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24', 'a0002 release / step0 A0002_CONFIG'),
    'input_manifest_sha256': ('4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e', 'C06-bound raw_run_01/input/INPUT.json (step0 INPUT)'),
    'input_shard_sha256': ('c1eae6b893d636a5ed5f7b8645dfc03bc1a79db773d27cd5911499fa484eedc5', 'C06-bound raw_run_01/input/history.npz (step0 HISTORY)'),
    'plan_sha256': ('7fa5fb7dfe3979f5d92d5941a09d4f4cc643468f9dbe0fc47beba368ec549a55', 'PLAN_TP_REAL.json, records/PRE_RUN_SHA_build_2.txt'),
    'gpu_bus_id': ('00000001:01:00.0', 'formal config gpu_bus_id; a0002 launcher admission'),
    'gpu_budget_s': (2700, 'dispatch section 2: 45 minutes from GPU init to process exit'),
    'idle_mib_max': (64, 'own admission bound; a0002 admission saw 1 MiB idle'),
    'rows_per_rep': ({'formal': 3256, 'certificate': 3256, 'N1': 3224, 'N1b': 3224, 'N2': 3256},
                     'enumerate_actions on the window (n_valid 32, 104 candidates; DRY on 142, record 2172); N1/N1b 31 slots x 104'),
    'batch': ({'formal': 128, 'certificate': 1, 'N1': 128, 'N1b': 128, 'N2': 128}, 'dispatch section 4; PLAN_TP_REAL 7fa5fb7d'),
}
ROWS = []


def row(name, ok, observed, expected):
    status = ok if isinstance(ok, str) else ('PASS' if ok else 'FAIL')
    ROWS.append((name, status))
    print('%-6s %-4s observed=%s expected=%s' % (name, status, json.dumps(observed, sort_keys=True, default=str)[:900],
                                                json.dumps(expected, sort_keys=True, default=str)[:400]))


def jl(path):
    return [json.loads(x) for x in Path(path).read_text(encoding='utf-8').splitlines() if x.strip()]


def pattern(rows, batch):
    full, tail = divmod(rows, batch)
    return [batch] * full + ([tail] if tail else [])


def main(run_dir, launch_dir=None, launch_stdout=None, launch_script=None):
    run = Path(run_dir)
    s = json.loads((run / 'SUMMARY.json').read_text(encoding='utf-8'))
    ev = jl(run / 'EVENTS.jsonl')
    m = s['model']
    adm = None
    if launch_stdout:
        text = Path(launch_stdout).read_text(encoding='utf-8', errors='replace')
        lines = text.splitlines()
        adm = json.loads(next(x[6:] for x in lines if x.startswith('ADM06 ')))
        adm_bad = json.loads(next(x[10:] for x in lines if x.startswith('ADM06_BAD ')))
    # T1 correct weights and label-free input
    cont = m.get('container') or {}
    obs = {'checkpoint_epoch': m.get('checkpoint_epoch'), 'lineage_completed_epochs': m.get('lineage_completed_epochs'),
           'run_id': m.get('run_id'), 'formal_config_sha256': m.get('formal_config_sha256'),
           'cl89_epoch_completed': (cont.get('cl89_meta') or {}).get('epoch_completed'),
           'strict_load': cont.get('strict_load'), 'checkpoint_sha256': m.get('checkpoint_sha256')}
    ok = (obs['checkpoint_epoch'] == 40 and obs['lineage_completed_epochs'] == 40 and obs['run_id'] == EXPECT['run_id'][0]
          and obs['formal_config_sha256'] == EXPECT['formal_config_sha256'][0] and obs['cl89_epoch_completed'] == 40
          and obs['strict_load'] == {'missing': [], 'unexpected': []} and bool(obs['checkpoint_sha256']))
    if adm is not None:
        last = adm.get('epoch_last') or {}
        obs['admission_epoch_last_sha256'] = (last.get('lineage_row') or {}).get('checkpoint_sha256')
        ok = ok and obs['admission_epoch_last_sha256'] == obs['checkpoint_sha256'] and (last.get('lineage_row') or {}).get('epoch') == 40
    row('T1.1', ok, obs, {'epoch': 40, 'run_id': EXPECT['run_id'][0], 'config': EXPECT['formal_config_sha256'][0][:8],
                          'strict_load': 'missing [] unexpected []', 'sha': 'equal to the admission epoch-40 lineage row'})
    if adm is not None:
        idx = {k: next((i for i, x in enumerate(lines) if x.startswith(k)), None) for k in ('ADMISSION_PASS', 'CHAIN_PID')}
        ok = (adm_bad == [] and adm.get('completed_epochs') == 40 and adm.get('publications_ok') == 40
              and adm.get('runner_live') is False and adm.get('training_live') is False
              and (adm.get('terminal') or {}).get('rc') == 0 and len(adm.get('end_record_paths', [])) == 1
              and None not in idx.values() and idx['ADMISSION_PASS'] < idx['CHAIN_PID'])
        row('T1.2', ok, {'bad': adm_bad, 'epochs': adm.get('completed_epochs'), 'publications_ok': adm.get('publications_ok'),
                         'terminal': adm.get('terminal'), 'runner_live': adm.get('runner_live'),
                         'training_live': adm.get('training_live'), 'end_records': adm.get('end_record_paths'), 'order': idx},
            {'bad': [], 'epochs': 40, 'publications_ok': 40, 'terminal_rc': 0, 'live': False, 'end_records': 1,
             'order': 'ADMISSION_PASS before CHAIN_PID'})
    else:
        row('T1.2', 'NOT_APPLICABLE', 'no launch output (local rehearsal)', '06 terminal admission')
    inp = s['input']
    ok = (inp['manifest_sha256'] == EXPECT['input_manifest_sha256'][0] and inp['shard_sha256'] == EXPECT['input_shard_sha256'][0]
          and s.get('labels_read') is False and s.get('scientific_ledger') is False)
    row('T1.3', ok, {'manifest': inp['manifest_sha256'], 'shard': inp['shard_sha256'], 'labels_read': s.get('labels_read'),
                     'scientific_ledger': s.get('scientific_ledger')},
        {'manifest': EXPECT['input_manifest_sha256'][0], 'shard': EXPECT['input_shard_sha256'][0], 'labels_read': False})
    gi = next((e for e in ev if e['kind'] == 'gpu_init_done'), {})
    bus = [b.get('bus_id') for b in gi.get('bus', [])]
    s4 = s.get('s4_future_check') or {}
    obs = {'mode': s.get('mode'), 'matmul_precision': m.get('matmul_precision'), 'formal_precision': m.get('float32_matmul_precision'),
           'torch_reported': gi.get('matmul_precision'), 'precision': m.get('precision'), 'device_name': gi.get('device_name'),
           'bus': bus, 'intention_points_sha256': m.get('intention_points_sha256'), 's4_pass': s4.get('pass')}
    ok = (s.get('mode') == 'real' and obs['matmul_precision'] == obs['formal_precision'] == obs['torch_reported'] == 'highest'
          and bus == [EXPECT['gpu_bus_id'][0]] and 'A100' in str(obs['device_name']) and obs['s4_pass'] is True
          and bool(obs['intention_points_sha256']))
    row('T1.4', ok, obs, {'mode': 'real', 'precision': 'highest in all three places', 'bus': EXPECT['gpu_bus_id'][0],
                          'device': 'A100', 's4_pass': True})
    # T2 packing/actions and the planned output path
    segres = {r['segment']: r for r in s['segments']}
    rb = json.loads((run / 'READBACK_TP.json').read_text(encoding='utf-8')) if (run / 'READBACK_TP.json').is_file() else {}
    for name in ('formal', 'certificate', 'N1', 'N1b', 'N2'):
        r = segres.get(name, {})
        d = run / name
        if not (d / 'SEGMENT_RESULT.json').is_file():
            row('T2.' + name, 'NOT_MEASURED', r.get('stop_reason'), 'segment ran')
            continue
        bt = np.load(str(d / 'BATCH_TIMES.npy'))
        n = [int(x) for x in bt[:, 0]] if len(bt) else []
        per = pattern(EXPECT['rows_per_rep'][0][name], EXPECT['batch'][0][name])
        reps = r['completed_repetitions']
        if reps == 0:
            row('T2.' + name, 'NOT_MEASURED', {'stop_reason': r.get('stop_reason'), 'partial': r.get('partial_repetition')},
                'at least one completed repetition')
            continue
        ledger = jl(d / 'LEDGER.jsonl') if (d / 'LEDGER.jsonl').is_file() else []
        ok = (r['batch_size'] == EXPECT['batch'][0][name] and n[:len(per) * reps] == per * reps
              and len(ledger) == reps and rb.get('segments', {}).get(name, {}).get('match_summary') is True)
        row('T2.' + name, ok, {'batch_size': r['batch_size'], 'reps': reps, 'ledger_rows': len(ledger),
                                'first_rep_batches': n[:len(per)][:3] + ['...'] + n[len(per) - 2:len(per)],
                                'batches_logged': len(n), 'readback': rb.get('segments', {}).get(name)},
            {'batch_size': EXPECT['batch'][0][name], 'per_rep': '%d x %d + tail %d' % (len(per) - (1 if per[-1] != per[0] else 0),
                                                                                      per[0], per[-1] if per[-1] != per[0] else 0),
             'ledger_rows': 'completed reps', 'readback': 'match_summary true'})
    row('T2.plan', s.get('plan_sha256') == EXPECT['plan_sha256'][0], s.get('plan_sha256'), EXPECT['plan_sha256'][0])
    ident = rb.get('formal_certificate_action_identities_equal')
    row('T2.id', 'NOT_MEASURED' if ident is None and rb.get('all_match') is True else (ident is True and rb.get('all_match') is True),
        {k: rb.get(k) for k in ('formal_certificate_action_identities_equal', 'all_match', 'labels_read')},
        {'formal_certificate_action_identities_equal': True, 'all_match': True})
    # T3 counting unit and wall including writes
    for name, r in segres.items():
        if 'completed_input_rows' not in r:
            continue
        per = EXPECT['rows_per_rep'][0][name]
        recomputed = (r['completed_input_rows'] / r['wall_to_last_completed_write_s']) if r['completed_input_rows'] else None
        parts = r['edit_check_s'] + r['forward_s'] + r['write_s']
        if r['completed_repetitions'] == 0:  # r2: nothing completed; the property is that nothing is counted
            ok = r['completed_input_rows'] == 0 and r['r_end_to_end_rows_per_s'] is None
        else:
            ok = (r['completed_input_rows'] == r['completed_repetitions'] * per
                  and abs(recomputed - r['r_end_to_end_rows_per_s']) <= 1e-9 * recomputed
                  and r['wall_s'] + 1e-6 >= parts and r['wall_to_last_completed_write_s'] <= r['wall_s'] + 1e-9)
        row('T3.' + name, ok, {'rows': r['completed_input_rows'], 'reps': r['completed_repetitions'],
                                'partial': r.get('partial_repetition'), 'r': r['r_end_to_end_rows_per_s'], 'r_recomputed': recomputed,
                                'wall_s': r['wall_s'], 'wall_to_last_write_s': r['wall_to_last_completed_write_s'],
                                'edit+forward+write_s': parts},
            {'rows': 'reps x %d (partial excluded)' % per, 'r': 'rows / wall to last completed write', 'wall_s': '>= edit+forward+write'})
    # T4 total limit and handover
    if launch_dir:
        L = Path(launch_dir)
        t_init = next(e['unix'] for e in ev if e['kind'] == 'gpu_init_begin')
        t_exit = float((L / 't_exit_unix').read_text().strip())
        dl = next(e for e in ev if e['kind'] == 'deadline_set')
        done = next((e for e in ev if e['kind'] == 'gpu_work_done'), None)
        span = t_exit - t_init
        row('T4.1', span <= EXPECT['gpu_budget_s'][0], {'gpu_init_begin_unix': t_init, 'process_exit_unix': t_exit, 'span_s': span,
                                                        'stop_new_batches_at_t_proc': dl['t_proc'] + dl['stop_new_batches_in_s'],
                                                        'gpu_work_done_t_proc': done and done['t_proc']},
            {'span_s': '<= %d' % EXPECT['gpu_budget_s'][0]})
        rc = (L / 'tp.rc').read_text().strip()
        apps = [x for x in (L / 'release_apps.csv').read_text().splitlines() if x.strip()]
        gpu = [x for x in (L / 'release_gpu.csv').read_text().splitlines() if x.strip()]
        used = int(gpu[1].split(',')[3].strip().split()[0]) if len(gpu) > 1 else None
        uuid = gpu[1].split(',')[1].strip() if len(gpu) > 1 else None
        ok = len(apps) == 1 and used is not None and used <= EXPECT['idle_mib_max'][0] and uuid == 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
        row('T4.2', ok, {'tp_rc': rc, 'apps_lines': apps, 'gpu': gpu}, {'apps': 'header only', 'memory_used_mib': '<= 64', 'uuid': 'GPU1'})
        chain_server = hashlib.sha256((L / 'chain.sh').read_bytes()).hexdigest()
        sent = Path(launch_script).read_text(encoding='ascii').split("<<'CHAIN'\n", 1)[1].split('\nCHAIN\n', 1)[0] + '\n'
        chain_sent = hashlib.sha256(sent.encode('ascii')).hexdigest()
        printed = next((x.split()[0] for x in lines if x.endswith('/chain.sh') and len(x.split()[0]) == 64), None)
        row('T4.3', chain_server == chain_sent == printed, {'server_chain_sha256': chain_server, 'printed': printed},
            {'sent_chain_sha256': chain_sent, 'meaning': 'only timeout on its own child group ends the run'})
    else:
        for name in ('T4.1', 'T4.2', 'T4.3'):
            row(name, 'NOT_APPLICABLE', 'no launch dir (local rehearsal)', 'launch evidence')
    fails = [n for n, st in ROWS if st == 'FAIL']
    print('SUMMARY rows=%d fail=%s' % (len(ROWS), fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:5]))
