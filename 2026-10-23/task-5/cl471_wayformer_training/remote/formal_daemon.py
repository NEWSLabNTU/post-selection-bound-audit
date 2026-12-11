"""CL471 formal launch daemon on 142 (stdlib only; runs detached: nohup setsid).

Conditions (PROMPT_CL471 section 4), checked every 10 minutes until met:
  A. /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt exists (written by repack_daemon only after 20 roots verified with 0 differences);
  B. /home/thsxw/wf_train/GATES_PASSED.json says gate 1 (entry equivalence) passed;
  C. GPU 1 and GPU 0's MIG instance idle: memory.used <= 1024 MiB each and no compute process of anyone.
Then: frozen manifest/roots for the 20 roots, one formal application + config per run, and 20261006 on GPU 1 + 20261007 on the MIG
instance start together.  20261008 starts on the first card whose run finished (status finished), once that card is idle.
A run that exits without status finished is an interruption: same seed restarts from step 0 under a new run identity (v2, v3, ...), the old
root is marked by <root>.INTERRUPTED_UNUSED.txt next to it (the root itself is not touched).
Every loop: status lines every 10 completed epochs appended to /tmp3/thsxw_wf/train/STATUS_CL471.md; first-1,000-step summaries written
to /tmp3/thsxw_wf/train/<run>.first1000.json; nvidia-smi memory peaks sampled each minute while a run is below 1,000 steps.
State: /home/thsxw/wf_train/daemon_state.json.  Liveness is the child process (Popen.poll and /proc), not a completion marker.
CL471 supplement 01: if the same seed is interrupted twice within 6 hours it is not restarted again; ALERT_<seed>.txt is written in
/tmp3/thsxw_wf/train with both end times and results, the other runs continue, and the local watcher reports it.
"""
import glob, hashlib, json, math, os, struct, subprocess, sys, time

W = '/home/thsxw/wf_train'
PY = '/home/thsxw/cl464/venv310/bin/python'
LZF = '/tmp3/thsxw_wf/repack/lzf'
OUT = '/tmp3/thsxw_wf/train'
STATUS = OUT + '/STATUS_CL471.md'
STATE = W + '/daemon_state.json'
CARDS = {'gpu1': {'uuid': 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe', 'bus': '00000001:01:00.0', 'index': '1',
                  'parent': 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'},
         'mig0': {'uuid': 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8', 'bus': '00000000:01:00.0', 'index': '0',
                  'parent': 'GPU-d675772b-2b14-5155-8855-14786b425f58'}}
FIRST = [(20261006, 'gpu1'), (20261007, 'mig0')]
THIRD = 20261008
ALERT_WINDOW_S = 6 * 3600  # supplement 01
GIB = 1 << 30
procs = {}


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def log(*a):
    print(now(), *a, flush=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {'prepared': False, 'runs': {}, 'reported': {}, 'third_started': False, 'peaks': {}}


def save_state(s):
    with open(STATE + '.part', 'w') as f:
        json.dump(s, f, indent=1, sort_keys=True)
    os.replace(STATE + '.part', STATE)


def smi(args):
    return subprocess.run(['nvidia-smi'] + args, capture_output=True, text=True, timeout=60).stdout


def card_state():
    used = {}
    for line in smi(['--query-gpu=index,memory.used', '--format=csv,noheader,nounits']).strip().splitlines():
        i, m = [x.strip() for x in line.split(',')]
        used[i] = int(float(m))
    apps = []
    for line in smi(['--query-compute-apps=gpu_uuid,pid,used_memory', '--format=csv,noheader,nounits']).strip().splitlines():
        parts = [x.strip() for x in line.split(',')]
        if len(parts) >= 2:
            apps.append({'gpu_uuid': parts[0], 'pid': parts[1]})
    return used, apps


def card_idle(name, own_pids=()):
    used, apps = card_state()
    c = CARDS[name]
    mine = [a for a in apps if a['gpu_uuid'] in (c['uuid'], c['parent'])]
    others = [a for a in mine if a['pid'] not in own_pids]
    return used.get(c['index'], 10 ** 9) <= 1024 and not others, {'memory_used_mib': used.get(c['index']), 'apps': mine}


def products():
    ok = sorted(os.path.basename(p)[:-3] for p in glob.glob('/tmp3/thsxw_wf/repack/markers/*.ok'))
    return sorted(ok, key=lambda p: p.split('-batch-')[1][:4])


def prepare(s):
    prods = products()
    assert len(prods) == 20, prods
    r = subprocess.run([PY, '-B', W + '/tools/make_frozen.py', W + '/entry', W + '/frozen', 'f20'] + prods, capture_output=True, text=True)
    log('make_frozen', r.returncode, r.stdout[-800:], r.stderr[-800:])
    assert r.returncode == 0
    s['frozen'] = json.loads(r.stdout.strip().splitlines()[-1])
    s['prepared'] = True
    save_state(s)


def make_run(s, seed, card, version):
    rid = 'formal-s%d-v%d' % (seed, version)
    ctl = W + '/control/%s.stop_request.json' % rid
    app = W + '/configs/application_%s.json' % rid
    row = {'run_identity': rid, 'seed': seed, 'devices': [0], 'output_dir': OUT + '/' + rid, 'controlled_stop': {'control_path': ctl},
           'load_num_workers': 8, 'gpu_allocator_limit_mib': None, 'budget_reservation_bytes': 40 * GIB, 'budget_save_hard_limit_bytes': 256 << 20,
           'budget_log_reserve_bytes': 2 * GIB, 'budget_recovery_copy_reserve_bytes': 256 << 20, 'budget_failure_retention_reserve_bytes': 64 << 20,
           'budget_verification_reserve_bytes': 16 << 20}
    doc = {'schema': 'cl99-formal-run-application-v1', 'stage_name': 'wayformer_training', 'formal_stage_cap_bytes': 3 * 40 * GIB,
           'preregistered_recovery_reasons': ['有证据的基础设施中断', 'checkpoint 完整性故障', '与评分无关的入口／运行错误'],
           'decisions': {'ruling': 'RULINGS_2026-11-21_2026_wayformer_training_settings.md (confirmed by PROMPT_CL471)', 'card': card,
                         'others_on_card_policy': 'start only on an idle card; others later on the card are recorded, not stopped'},
           'runs': [row]}
    with open(app, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1, sort_keys=True)
    cfg = W + '/configs/%s.json' % rid
    pin = json.load(open(W + '/GATES_PASSED.json'))['pin_memory']
    r = subprocess.run([PY, '-B', W + '/tools/make_config.py', 'formal', cfg, 'run_identity=' + rid, 'seed=%d' % seed, 'device=' + CARDS[card]['uuid'],
                        'bus=' + CARDS[card]['bus'], 'pin=%d' % (1 if pin else 0), 'frozen_tag=f20', 'out_root=' + OUT, 'controlled_stop=' + ctl,
                        'application=' + app, 'exceptions=' + W + '/configs/approved_env_exceptions_142.json'], capture_output=True, text=True)
    log('make_config', rid, r.returncode, r.stdout.strip(), r.stderr[-500:])
    assert r.returncode == 0
    return rid, cfg


def launch(s, seed, card, version):
    rid, cfg = make_run(s, seed, card, version)
    csha = sha(cfg)
    out = open(W + '/logs/%s.out' % rid, 'ab')
    err = open(W + '/logs/%s.err' % rid, 'ab')
    p = subprocess.Popen(['/usr/bin/python3', '-B', '-I', '-S', 'entry_launcher.py', '--config', cfg, '--config-sha256', csha, '--mode', 'train'],
                         cwd=W + '/entry', stdout=out, stderr=err, stdin=subprocess.DEVNULL, start_new_session=True)
    procs[rid] = p
    s['runs'][rid] = {'seed': seed, 'card': card, 'version': version, 'pid': p.pid, 'config': cfg, 'config_sha256': csha, 'started': now(),
                      'state': 'running'}
    save_state(s)
    log('launched', rid, 'pid', p.pid, 'card', card)


def alive(rid, info):
    p = procs.get(rid)
    if p is not None:
        return p.poll() is None
    try:
        return 'train_entry.py' in open('/proc/%d/cmdline' % info['pid'], 'rb').read().decode('utf-8', 'replace')
    except OSError:
        return False


def result_of(rid):
    try:
        lines = [l for l in open(W + '/logs/%s.out' % rid, encoding='utf-8', errors='replace').read().splitlines() if l.startswith('{')]
        return json.loads(lines[-1]) if lines else {}
    except Exception as exc:
        return {'parse_error': repr(exc)}


def run_dir(rid):
    d = glob.glob(OUT + '/%s/runs/*/' % rid)
    return d[0] if d else None


def loss_finite(hexs):
    try:
        return all(math.isfinite(struct.unpack('<f', bytes.fromhex(h))[0]) for h in hexs)
    except Exception:
        return None


def status_lines(s):
    for rid, info in s['runs'].items():
        d = run_dir(rid)
        if not d:
            continue
        lin = OUT + '/%s/RUN_LINEAGE.jsonl' % rid
        epochs = 0
        if os.path.exists(lin):
            epochs = sum(1 for l in open(lin) if '"checkpoint_complete"' in l)
        done = s['reported'].get(rid, 0)
        while epochs >= done + 10:
            lo, hi = done + 1, done + 10
            times, losses = [], []
            tp, sp = d + 'timing_rank0.jsonl', d + 'step_log_rank0.jsonl'
            if os.path.exists(tp):
                for l in open(tp):
                    r = json.loads(l)
                    if lo <= r['epoch'] <= hi:
                        times.append(r['before_batch_s'] + r['batch_s'])
            if os.path.exists(sp):
                for l in open(sp):
                    r = json.loads(l)
                    if lo <= r['epoch'] <= hi:
                        losses.append(r['loss_hex'])
            mean = sum(times) / len(times) if times else None
            fin = loss_finite(losses)
            line = '| %s | %s | seed %d | epoch %d | mean %.4f s/step (%d steps) | loss finite: %s |' % (now(), rid, info['seed'], hi, mean or float('nan'), len(times), fin)
            if not os.path.exists(STATUS):
                with open(STATUS, 'w') as f:
                    f.write('| time | run | seed | epoch | mean step time | loss |\n|---|---|---|---|---|---|\n')
            with open(STATUS, 'a') as f:
                f.write(line + '\n')
            done = hi
            s['reported'][rid] = done
            save_state(s)
            log('status', line)


def first1000(s):
    pending = False
    for rid, info in s['runs'].items():
        target = OUT + '/%s.first1000.json' % rid
        if os.path.exists(target):
            continue
        d = run_dir(rid)
        tp = d + 'timing_rank0.jsonl' if d else None
        rows = [json.loads(l) for l in open(tp)] if tp and os.path.exists(tp) else []
        if len(rows) < 1000:
            pending = info['state'] == 'running'
            continue
        t = rows[20:1000]
        it = [r['before_batch_s'] + r['batch_s'] for r in t]
        res = {'run': rid, 'steps': 1000, 'mean_iter_s_steps_21_1000': sum(it) / len(it), 'median': sorted(it)[len(it) // 2],
               'mean_before_batch_s': sum(r['before_batch_s'] for r in t) / len(t), 'mean_batch_s': sum(r['batch_s'] for r in t) / len(t),
               'waits_over_0p5': sum(1 for r in t if r['before_batch_s'] > 0.5), 'nvidia_smi_peak_mib_sampled': s['peaks'].get(info['card']),
               'started': info['started'], 'written': now()}
        res['eta_hours_150_epochs'] = 150 * 5515 * res['mean_iter_s_steps_21_1000'] / 3600
        with open(target, 'w') as f:
            json.dump(res, f, indent=1)
        log('first1000', json.dumps(res))
    return pending


def main():
    s = load_state()
    log('daemon start; state', json.dumps({k: v for k, v in s.items() if k != 'frozen'})[:500])
    while True:
        try:
            if not s['prepared']:
                a = os.path.exists(LZF + '/SHA256SUMS_LZF.txt')
                b = os.path.exists(W + '/GATES_PASSED.json') and json.load(open(W + '/GATES_PASSED.json')).get('gate1_passed') is True
                log('conditions A(lzf sums)=%s B(gate1)=%s' % (a, b))
                if a and b:
                    prepare(s)
            if s['prepared'] and not s['runs']:
                ok = [card_idle(c) for _, c in FIRST]
                log('idle check', json.dumps([o[1] for o in ok]))
                if all(o[0] for o in ok):
                    for seed, card in FIRST:
                        launch(s, seed, card, 1)
            # monitor
            for rid, info in list(s['runs'].items()):
                if info['state'] != 'running' or alive(rid, info):
                    continue
                res = result_of(rid)
                info['ended'] = now()
                info['result'] = {k: res.get(k) for k in ('status', 'exit_code', 'completed_epochs', 'refused', 'failed', 'stopped')}
                if res.get('status') == 'finished' and res.get('exit_code') == 0:
                    info['state'] = 'finished'
                    log('finished', rid)
                else:
                    info['state'] = 'interrupted_unused'
                    with open(OUT + '/%s.INTERRUPTED_UNUSED.txt' % rid, 'w') as f:
                        f.write('中断，未使用 / interrupted, not used. ended %s; result %s\n' % (info['ended'], json.dumps(info['result'], ensure_ascii=False)))
                    log('interrupted', rid, json.dumps(info['result'], ensure_ascii=False))
                    info['ended_epoch_s'] = time.time()
                    hist = s.setdefault('interruptions', {}).setdefault(str(info['seed']), [])
                    hist.append({'run': rid, 'ended': info['ended'], 'ended_epoch_s': info['ended_epoch_s'], 'result': info['result']})
                    recent = [h for h in hist if info['ended_epoch_s'] - h['ended_epoch_s'] <= ALERT_WINDOW_S]
                    if len(recent) >= 2:  # supplement 01: second interruption of this seed within 6 hours -> no further restart
                        info['restart_pending'] = False
                        info['alert'] = True
                        with open(OUT + '/ALERT_%d.txt' % info['seed'], 'w', encoding='utf-8') as f:
                            f.write('seed %d interrupted twice within 6 hours; not restarted (CL471 supplement 01).\n' % info['seed'])
                            for h in recent[-2:]:
                                f.write('%s ended %s result %s\n' % (h['run'], h['ended'], json.dumps(h['result'], ensure_ascii=False)))
                        log('ALERT', info['seed'], 'two interruptions within 6 h; no restart')
                    else:
                        info['restart_pending'] = True
                save_state(s)
            # restarts first, then the third seed
            busy = {i['card'] for i in s['runs'].values() if i['state'] == 'running'}
            own = [str(i['pid']) for i in s['runs'].values() if i['state'] == 'running']
            for rid, info in list(s['runs'].items()):
                if info.get('restart_pending') and info['card'] not in busy and card_idle(info['card'], own)[0]:
                    info['restart_pending'] = False
                    launch(s, info['seed'], info['card'], info['version'] + 1)
                    busy.add(info['card'])
            if not s['third_started']:
                for rid, info in list(s['runs'].items()):
                    if info['state'] == 'finished' and info['seed'] != THIRD and info['card'] not in busy and card_idle(info['card'], own)[0]:
                        s['third_started'] = True
                        launch(s, THIRD, info['card'], 1)
                        break
            # peaks while young runs exist, status lines
            used, _ = card_state()
            for name, c in CARDS.items():
                if name in busy:
                    s['peaks'][name] = max(s['peaks'].get(name, 0), used.get(c['index'], 0))
            young = first1000(s)
            status_lines(s)
            save_state(s)
            if s['runs'] and all(i['state'] != 'running' and not i.get('restart_pending') for i in s['runs'].values()) and \
                    sum(1 for i in s['runs'].values() if i['state'] == 'finished') >= 3:
                log('all three seeds finished; daemon exits')
                return
            time.sleep(60 if young else 600)  # idle-card wait: every 10 minutes (PROMPT_CL471 section 4)
        except Exception as exc:
            log('loop error', repr(exc))
            time.sleep(120)


if __name__ == '__main__':
    main()
