"""MTR nuPlan 08 MIG acceptance on 142, run without the PC (amendment f675e90e section 2, items 1-4).

Order as accepted on the whole card: s1 -> s2 -> ref_a -> ref_b -> compare identical (epochs 1, 2) -> ref_c resumed from A's
published epoch-1 checkpoint -> compare resume -> native_a -> native_b -> native description -> timing_non_strict.
Every GPU call: GPU0 empty first, `timeout -k 20s 1200s`, rc and times recorded, MIG memory sampled.
Verdict (the registered properties only): s1 summary PASS; s2 completed (a run without any divergence is recorded, not failed);
A/B identical at both epochs; C identical to A's suffix; both native runs completed.  Native distance, peak memory and the
timing arm are descriptions and never decide.  The first failing item stops the sequence and is recorded.
Signals: only this program's own children (subprocess timeout / timeout(1)).
usage: /usr/bin/python3 -I -S -B accept_mig08.py --mode real
       ... --mode rehearsal --out DIR [--bad ITEM]   no GPU: GPU calls are replaced by the stored whole-card outputs,
       the comparisons run for real on the stored whole-card runs; --bad ITEM injects one fault and must give FAIL.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path('/tmp3/thsxw_mtr_formal/mig08_acceptance_20261206')
OLD = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a')
PY = '/home/thsxw/cl464/venv310/bin/python'
GPU0 = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
NAS = '/home/thsxw/labdrive_home/mtr_formal/nuplan/mig08_acceptance_20261206'
GPU_ARMS = ('s1', 's2', 'ref_a', 'ref_b', 'ref_c', 'native_a', 'native_b', 'timing_non_strict')
SHORT = {a: str(i) for i, a in enumerate(GPU_ARMS)}


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%S%z')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


class Stop(Exception):
    pass


class Run:
    def __init__(self, out, mode, bad):
        self.out, self.mode, self.bad = out, mode, bad
        self.items, self.desc = {}, {}

    def log(self, event, **kw):
        row = dict({'t': now(), 'unix': round(time.time(), 3), 'event': event}, **kw)
        with open(self.out / 'accept.log', 'a') as f:
            f.write(json.dumps(row, sort_keys=True) + '\n')
            f.flush()
            os.fsync(f.fileno())
        print(json.dumps(row, sort_keys=True), flush=True)

    def item(self, name, ok, **detail):
        self.items[name] = dict(detail, ok=bool(ok))
        self.log('ITEM', name=name, ok=bool(ok), detail=detail)
        if not ok:
            raise Stop(name)

    # ---- device
    def gpu_free(self, tries=13):
        if self.mode == 'rehearsal':
            return True
        for _ in range(tries):
            q = ['nvidia-smi', '-i', GPU0]
            used = subprocess.run(q + ['--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60)
            apps = subprocess.run(q + ['--query-compute-apps=pid', '--format=csv,noheader'], capture_output=True, text=True, timeout=60)
            if used.returncode == 0 and apps.returncode == 0 and not apps.stdout.strip() and int(used.stdout.strip()) <= 64:
                return True
            time.sleep(5)
        return False

    def sample(self, stop, rows):
        while not stop.wait(5):
            r = subprocess.run(['nvidia-smi', '-i', GPU0, '--query-gpu=memory.used', '--format=csv,noheader,nounits'], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip().isdigit():
                rows.append(int(r.stdout.strip()))

    # ---- one GPU call
    def gpu(self, arm, args, cwd):
        self.log('GPU_START', arm=arm)
        if self.mode == 'rehearsal':
            src = OLD / ('ref_c' if arm == 'ref_c' else arm)
            out, err = src / 'stdout.log', src / 'stderr.log'
            text = out.read_text(errors='replace') if out.is_file() else ''
            (self.out / (arm + '.stdout')).write_text(text)
            rc = 1 if self.bad == arm + '_rc' else 0
            self.log('GPU_END', arm=arm, rc=rc, standin=str(src))
            return rc, text, {}
        if not self.gpu_free():
            raise Stop('GPU0 not empty before ' + arm)
        conf = json.loads((ROOT / arm / 's2_bound.json').read_bytes())['fields']
        env = dict(os.environ)
        for k in ('CUDA_VISIBLE_DEVICES', 'LD_PRELOAD', 'PYTHONPATH'):
            env.pop(k, None)
        tmp, home, cache = ROOT / 't' / SHORT[arm], ROOT / arm / 'home', ROOT / arm / 'cache'
        for p in (tmp, home, cache):
            p.mkdir(parents=True, exist_ok=True)
        env.update(conf['required_process_env']['value'])
        for k in ('TMPDIR', 'TMP', 'TEMP'):
            env[k] = str(tmp)
        for k in ('XDG_CACHE_HOME', 'XDG_CONFIG_HOME', 'XDG_DATA_HOME', 'MPLCONFIGDIR', 'CUDA_CACHE_PATH', 'TORCH_HOME', 'TORCH_EXTENSIONS_DIR'):
            env[k] = str(cache)
        env.update(HOME=str(home), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', WANDB_MODE='disabled')
        if env['CUDA_VISIBLE_DEVICES'] != MIG:
            raise Stop('config device is not the MIG instance: ' + arm)
        rows, stop = [], threading.Event()
        th = threading.Thread(target=self.sample, args=(stop, rows), daemon=True)
        t0 = time.time()
        so, se = ROOT / arm / 'stdout.log', ROOT / arm / 'stderr.log'
        th.start()
        with open(so, 'xb') as fo, open(se, 'xb') as fe:
            rc = subprocess.run(['timeout', '-k', '20s', '1200s', PY, '-B', '-u'] + args, cwd=str(cwd), env=env,
                                stdin=subprocess.DEVNULL, stdout=fo, stderr=fe).returncode
        stop.set()
        th.join(10)
        res = {'seconds': round(time.time() - t0, 1), 'mig_memory_mib_peak_sampled': max(rows) if rows else None}
        self.log('GPU_END', arm=arm, rc=rc, stderr_tail=se.read_bytes()[-600:].decode('utf-8', 'replace'), **res)
        return rc, so.read_text(errors='replace'), res

    def segment(self, arm):
        rc, text, res = self.gpu(arm, ['-I', '-S', str(ROOT / arm / 'entry/entry_launcher.py'), '--mode', 'segment', '--config',
                                       str(ROOT / arm / 's2_bound.json'), '--config-sha256', sha(ROOT / arm / 's2_bound.json')]
                                 if self.mode == 'real' else [], ROOT / arm)
        last = [json.loads(x) for x in text.splitlines() if x.startswith('{"branch_id"')]
        done = bool(last) and last[-1].get('status') == 'finished' and last[-1].get('completed_epochs') == 2
        return rc == 0 and done, dict(res, rc=rc, finished=done)

    def runs(self, arm):
        if self.mode == 'rehearsal':
            return OLD / {'ref_c': 'ref_a'}.get(arm, arm) / 'runs' / ('cl829-nuplan-142-short-ref_a-c' if arm == 'ref_c' else 'cl829-nuplan-142-short-%s-a' % arm)
        return ROOT / {'ref_c': 'ref_a'}.get(arm, arm) / 'runs' / ('cl829-nuplan-mig08-ref_a-c' if arm == 'ref_c' else 'cl829-nuplan-mig08-%s-a' % arm)

    def compare(self, name, mode, a, b, epoch, extra=()):
        if self.bad == name:
            a, b, mode = self.runs('native_a'), self.runs('native_b'), 'identical'
        base = OLD if self.mode == 'rehearsal' else ROOT
        env = dict(os.environ, HOME=str(self.out), PYTHONPATH=str(base / 'ref_a/entry'), CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='4')
        r = subprocess.run(['timeout', '-k', '20s', '900s', PY, '-B', str(ROOT / 'tools/compare_acceptance.py'), mode, str(a), str(b),
                            '--epoch', str(epoch)] + list(extra), capture_output=True, text=True, env=env, cwd=str(self.out))
        (self.out / (name + '.stdout')).write_text(r.stdout)
        (self.out / (name + '.stderr')).write_text(r.stderr)
        rep = [json.loads(x) for x in r.stdout.splitlines() if x.startswith('{')]
        return r.returncode, (rep[-1] if rep else {}), r.stderr[-400:]

    def prepare_c(self):
        if self.mode == 'rehearsal':
            return []
        a = ROOT / 'ref_a'
        doc = json.loads((a / 's2_bound.json').read_bytes())
        f, m = doc['fields'], doc['mtr']
        parent = Path(f['output_dir']['value'])
        lineage = parent / 'RUN_LINEAGE.jsonl'
        cp = [r for r in (json.loads(x) for x in lineage.read_text().splitlines()) if r.get('kind') == 'checkpoint_complete' and r['epoch'] == 1]
        if len(cp) != 1 or cp[0]['global_step'] != 2 or sha(cp[0]['checkpoint_path']) != cp[0]['checkpoint_sha256']:
            raise Stop('ref_a epoch-1 checkpoint not usable')
        cp = cp[0]
        ident = m['registered_identity']
        attempt = ident + '-c'
        if attempt not in json.loads(Path(m['registration']['path']).read_bytes())['attempt_ids']:
            raise Stop('C attempt not registered')
        d = ROOT / 'ref_c'
        d.mkdir()

        def write(p, o):
            with open(p, 'x') as h:
                json.dump(o, h, sort_keys=True, indent=2)
                h.write('\n')
            return {'path': str(p), 'sha256': sha(p)}
        reason = write(d / 'restart.json', dict(identity=ident, attempt_id=attempt, basis='planned_smoke_boundary', training_curve_used=False,
                                                evidence=dict(checkpoint_sha256=cp['checkpoint_sha256'], completed_epoch=1)))
        for k, v in dict(run_identity=attempt, output_dir=str(a / 'runs' / attempt), parent_roots=[dict(root_id=cp['root_id'], path=str(parent), lineage_sha256=sha(lineage))],
                         verification_roots=[], approved_verification_rule_version='cl94-crossroot-v1').items():
            f[k]['value'] = v
        m.update(restart=reason, mount_status_path=str(a / 'control/mount_status_c.json'))
        m['replica'] = dict(m['replica'], path=NAS + '/ref_c')
        cfg = write(d / 's2_bound.json', doc)
        self.log('RESUME_ORIGIN', config=cfg, checkpoint=cp['checkpoint_path'], checkpoint_sha256=cp['checkpoint_sha256'], run_id=cp['run_id'], root_id=cp['root_id'])
        return ['-I', '-S', str(a / 'entry/entry_launcher.py'), '--mode', 'resume', '--config', cfg['path'], '--config-sha256', cfg['sha256'],
                '--resume-checkpoint', cp['checkpoint_path'], '--resume-sha256', cp['checkpoint_sha256'], '--resume-run-id', cp['run_id'], '--resume-root-id', cp['root_id']]

    # ---- the sequence
    def go(self):
        rc, text, res = self.gpu('s1', [str(ROOT / 's1/check_attention_s1_real.py'), sha(ROOT / 's1/s2_bound.json')] if self.mode == 'real' else [], ROOT / 's1')
        summ = [json.loads(x.split(' ', 1)[1]) for x in text.splitlines() if x.startswith('CL829_S1_SUMMARY ')]
        self.item('s1', rc == 0 and len(summ) == 1 and summ[0]['result'] == 'PASS', rc=rc, summary=summ[-1] if summ else None, **res)
        rc, text, res = self.gpu('s2', [str(ROOT / 's2/run_womd_s2_241_r2.py'), sha(ROOT / 's2/s2_bound.json')] if self.mode == 'real' else [], ROOT / 's2')
        rep = [json.loads(x) for x in text.splitlines() if x.startswith('{"microbatch"')]
        if self.bad == 's2_no_divergence' and rep:
            rep[-1] = dict(rep[-1], observed_difference=False, observations=[dict(o, first_different=None) for o in rep[-1]['observations']])
        s2 = {'observed_difference': rep[-1]['observed_difference'], 'first_nodes': [(o['first_different'] or {}).get('node') for o in rep[-1]['observations']],
              'first_types': sorted({o['first_different']['type'] for o in rep[-1]['observations'] if o['first_different']}), 'nodes': rep[-1]['observations'][0]['nodes']} if rep else None
        self.item('s2', rc == 0 and bool(rep), rc=rc, report=s2, **res)
        for arm in ('ref_a', 'ref_b'):
            ok, d = self.segment(arm)
            self.item(arm, ok, **d)
        for ep in (1, 2):
            rc, rep, err = self.compare('identical_e%d' % ep, 'identical', self.runs('ref_a'), self.runs('ref_b'), ep)
            self.item('identical_e%d' % ep, rc == 0 and rep.get('result') == 'PASS', rc=rc, report=rep, stderr=err)
        rc, text, res = self.gpu('ref_c', self.prepare_c(), ROOT / 'ref_a')
        self.item('ref_c', rc == 0, rc=rc, **res)
        rc, rep, err = self.compare('resume', 'resume', self.runs('ref_a'), self.runs('ref_c'), 2)
        self.item('resume', rc == 0 and rep.get('result') == 'PASS', rc=rc, report=rep, stderr=err)
        for arm in ('native_a', 'native_b'):
            ok, d = self.segment(arm)
            self.item(arm, ok, **d)
        names = sorted(self.runs('native_a').glob('runs/*/parameter_names.json'))
        rc, rep, err = self.compare('native_description', 'native-description', self.runs('native_a'), self.runs('native_b'), 2,
                                    ['--parameter-names', str(names[0])] if names else [])
        self.desc['native_description'] = dict(rep, rc=rc, stderr=err if rc else '')
        try:
            ok, d = self.segment('timing_non_strict')
            self.desc['timing_non_strict'] = dict(d, ok=ok)
        except Stop as e:
            self.desc['timing_non_strict'] = {'ok': False, 'error': str(e)}
        self.desc['timing'] = {a: self.timing(a) for a in ('native_a', 'timing_non_strict')}

    def timing(self, arm):
        try:
            p, = self.runs(arm).glob('runs/*/timing_rank0.jsonl')
            rows = [json.loads(x) for x in p.read_text().splitlines()]
            keys = [k for k in rows[0] if isinstance(rows[0][k], float)]
            return {'rows': len(rows), 'mean': {k: round(sum(r[k] for r in rows) / len(rows), 6) for k in keys}}
        except Exception as e:
            return {'error': repr(e)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=('real', 'rehearsal'), required=True)
    ap.add_argument('--out')
    ap.add_argument('--bad')
    a = ap.parse_args()
    if a.mode == 'real' and (a.out or a.bad):
        sys.exit('real mode takes no overrides')
    out = ROOT / 'state' if a.mode == 'real' else Path(a.out)
    out.mkdir(parents=True, exist_ok=False)
    r = Run(out, a.mode, a.bad)
    r.log('START', mode=a.mode, bad=a.bad, argv=sys.argv, pid=os.getpid())
    result, why = 'PASS', None
    try:
        if a.mode == 'real':
            for line in (ROOT / 'SUMS.sha256').read_text().splitlines():
                want, name = line.split('  ', 1)
                if sha(ROOT / name) != want:
                    raise Stop('package file changed: ' + name)
        r.go()
    except Stop as e:
        result, why = 'FAIL', str(e)
    except Exception as e:
        result, why = 'FAIL', 'program error: %r' % (e,)
    doc = {'schema': 'mtr-nuplan08-mig-acceptance-v1', 'mode': a.mode, 'result': result, 'stopped_at': why, 'items': r.items, 'descriptions': r.desc,
           'device': MIG, 'time': now()}
    tmp = out / 'ACCEPTANCE_RESULT.json.part'
    tmp.write_text(json.dumps(doc, sort_keys=True, indent=1) + '\n')
    os.replace(tmp, out / 'ACCEPTANCE_RESULT.json')
    r.log('END', result=result, stopped_at=why, result_sha256=sha(out / 'ACCEPTANCE_RESULT.json'))
    return 0 if result == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())
