"""Server-side auto-resume for one MTR nuPlan seed (07 on GPU1, 08 on the MIG) on 142; supplement CL1017-21 section 2.
Runs detached on the server; nothing in it waits for the PC.  Pattern: the 241 one-time watcher (watch_s08_extra_once_20261210.py).

Rules (the owner's of 2026-12-07 for MTR WOMD 07/08, applied here by the supplement):
  CUDA launch timeout          -> a new attempt resumed from the last archived checkpoint, same seed and configuration
  out of memory in the first batch, no new checkpoint -> wait for the card, then resume from the same checkpoint as before
  anything else, or no archived checkpoint to resume from -> stop and report; no attempt is started
Further: never while a process of this seed is alive or another resume was claimed; at most max_resumes per seed; the stop cause
and its evidence are written to the run record before each resume; the card is the seed's own one, by UUID, and must be idle.
Sends no signal to any process.  A STOP file in the state directory ends the watcher while it waits (never an attempt).
usage: /usr/bin/python3 -I -S -B auto_resume_142.py --facts FACTS.json --facts-sha256 H [--check]
  --check: read-only test of every binding in the facts plus a trial rendering of the launchers; starts nothing."""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

TIMEOUT, OOM = 'cuda_launch_timeout', 'first_batch_out_of_memory'


def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_bytes())


def rows(path):
    return [json.loads(x) for x in Path(path).read_bytes().splitlines() if x.strip()] if Path(path).is_file() else []


def first_row(path):
    """First complete line of a step log that may still grow; None when there is none yet."""
    if not Path(path).is_file():
        return None
    with open(path) as h:
        line = h.readline()
    return json.loads(line) if line.endswith('\n') else None


class Stop(Exception):
    """No automatic resume: the reason code and what was seen."""

    def __init__(self, code, **seen):
        super().__init__(code)
        self.code, self.seen = code, seen


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise Stop('launcher_template_changed', expected_once=old, found=text.count(old))
    return text.replace(old, new)


def replace_line(text, start, new):
    found = [x for x in text.splitlines() if x.startswith(start)]
    if len(found) != 1:
        raise Stop('launcher_template_changed', expected_once=start, found=len(found))
    return replace_once(text, found[0], new)


def render_launcher(template, f, attempt, config, config_sha, origin):
    """The seed's own first launcher with the attempt, the configuration, the resume entry and the resume arguments put in."""
    t = replace_once(template, "ATTEMPT = ID + '-a%04d'" % f['first_attempt'], "ATTEMPT = ID + '-a%04d'" % attempt)
    t = replace_line(t, 'CONFIG = ', 'CONFIG = Path(%r)' % config)
    t = replace_once(t, "SHA = '%s'" % f['config_sha256'], "SHA = '%s'" % config_sha)
    t = replace_line(t, 'ENTRY = ', 'ENTRY = Path(%r)' % f['launch_entry'])
    args = [origin['checkpoint_path'], origin['checkpoint_sha256'], origin['run_id'], origin['root_id']]
    t = replace_once(t, "'--mode','train','--config',str(CONFIG),'--config-sha256',SHA]",
                     "'--mode','resume','--config',str(CONFIG),'--config-sha256',SHA,'--resume-checkpoint',%r,'--resume-sha256',%r,'--resume-run-id',%r,'--resume-root-id',%r]" % tuple(args))
    t = replace_once(t, "'tmp-n%s-a%d'" % (f['ss'], f['first_attempt']), "'tmp-n%s-a%d'" % (f['ss'], attempt))
    compile(t, 'launcher', 'exec')
    return t


class Watcher:
    def __init__(self, f, facts_sha):
        self.f, self.facts_sha = f, facts_sha
        self.state, self.ctrl, self.runs = Path(f['state']), Path(f['control']), Path(f['runs'])
        self.origin = None     # the checkpoint the current attempt started from; None for the seed's first attempt
        self.config = {'path': f['config'], 'sha256': f['config_sha256']}

    # ---- records
    def append(self, path, row):
        with open(path, 'a') as h:
            h.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')
            h.flush()
            os.fsync(h.fileno())

    def log(self, event, **kw):
        self.append(self.state / 'watch.log', dict({'t': now(), 'unix': round(time.time(), 3), 'pid': os.getpid(), 'event': event}, **kw))

    def record(self, event, **kw):
        """The run record of the seed: one line per decision, written before anything is started."""
        self.append(self.ctrl / 'RESUME_RECORD.jsonl', dict({'t': now(), 'event': event, 'watcher_facts_sha256': self.facts_sha}, **kw))

    def final(self, outcome, **kw):
        self.log('FINAL', outcome=outcome, **kw)
        p = self.state / 'WATCH_DONE.json'
        with open(str(p) + '.part', 'w') as h:
            json.dump(dict(kw, outcome=outcome, t=now(), seed=self.f['seed']), h, sort_keys=True, ensure_ascii=False)
        os.replace(str(p) + '.part', p)
        return 0 if outcome == 'TRAINED' else 1

    # ---- names
    def ident(self, k):
        return '%s-a%04d' % (self.f['identity'], k)

    def job(self, k):
        return self.ctrl / ('runner-' + self.ident(k))

    # ---- processes
    @staticmethod
    def alive(r):
        try:
            fields = Path('/proc', str(r['pid']), 'stat').read_text().rsplit(')', 1)[1].split()
            boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
        except (OSError, IndexError):
            return False
        return fields[19] == str(r['start_ticks']) and boot == r['boot_id'] and fields[0] != 'Z'

    def seed_processes(self, k):
        """Live processes of this seed: the recorded runner and training process, and any process naming one of its configurations."""
        found = [n for n in ('runner.json', 'training.json') if (self.job(k) / n).is_file() and self.alive(read(self.job(k) / n))]
        config, resumes = os.fsencode(self.f['config']), os.fsencode(str(self.ctrl / 'resume_a'))
        for p in Path('/proc').iterdir():
            if not p.name.isdecimal() or int(p.name) == os.getpid():
                continue
            try:
                argv = (p / 'cmdline').read_bytes().split(b'\0')
            except OSError:
                continue
            if any(a == config or a.startswith(resumes) for a in argv):
                found.append(int(p.name))
        return found

    # ---- the card and the archive volume
    def card_idle(self):
        q = ['nvidia-smi', '-i', self.f['gpu_uuid']]
        try:
            a = subprocess.run(q + ['--query-compute-apps=pid', '--format=csv,noheader'], capture_output=True, text=True, timeout=60)
            m = subprocess.run(q + ['--query-gpu=memory.used,utilization.gpu', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=60)
            if a.returncode or m.returncode:
                return False, 'query rc %s %s' % (a.returncode, m.returncode)
            used, util = [x.strip() for x in m.stdout.strip().split(',')]
            idle = not a.stdout.strip() and int(used) <= 64 and util in ('0', '[N/A]', 'N/A')
            return idle, 'idle' if idle else 'busy: processes %s' % ','.join(a.stdout.split()[:8])
        except Exception as e:
            return False, 'query error %s' % type(e).__name__

    def nas_ok(self):
        m = self.f['nas_mount']
        line = [x for x in open('/proc/self/mountinfo') if ' %s ' % m['path'] in x and x.rstrip().split(' - ')[1].split()[:2] == [m['fstype'], m['source']]]
        try:  # a hung network mount must not hang the watcher
            return bool(line) and subprocess.run(['timeout', '-k', '5s', '20s', 'test', '-w', self.f['nas']], timeout=60).returncode == 0
        except Exception:
            return False

    def stop_requested(self):
        if (self.state / 'STOP').exists():
            raise Stop('stopped_by_file')

    def wait(self, what, test, need=1):
        seen, last, beat = 0, None, 0.0
        while True:
            self.stop_requested()
            ok, detail = test()
            seen = seen + 1 if ok else 0
            if seen >= need:
                return detail
            if detail != last or time.time() - beat >= self.f['heartbeat']:
                self.log('WAIT_' + what, detail=detail)
                last, beat = detail, time.time()
            time.sleep(self.f['poll'])

    # ---- one ended attempt
    def progress(self, k):
        out = self.runs / self.ident(k)
        lin = [r for r in rows(out / 'RUN_LINEAGE.jsonl') if r['kind'] == 'checkpoint_complete']
        steps = sorted((out / 'runs').glob('*/step_log_rank0.jsonl')) if (out / 'runs').is_dir() else []
        return {'attempt': self.ident(k), 'checkpoints': len(lin), 'last_epoch': lin[-1]['epoch'] if lin else None,
                'step_log_age_s': round(time.time() - steps[0].stat().st_mtime) if steps else None}

    def wait_attempt(self, k):
        """Returns the launcher's terminal record once this attempt has ended."""
        beat, state = 0.0, None
        while True:
            self.stop_requested()
            p = self.job(k) / 'terminal.json'
            if p.is_file():
                return read(p)
            runner = self.job(k) / 'runner.json'
            new = 'RUNNING' if runner.is_file() else 'WAIT_FIRST_LAUNCH'
            if new == 'RUNNING' and not self.alive(read(runner)):
                time.sleep(2 * self.f['poll'])
                if p.is_file():
                    return read(p)
                raise Stop('launcher_ended_without_a_record', runner=read(runner), still_alive=self.seed_processes(k))
            if new != state or time.time() - beat >= self.f['heartbeat']:
                self.log(new, **(self.progress(k) if new == 'RUNNING' else {'attempt': self.ident(k)}))
                state, beat = new, time.time()
            time.sleep(self.f['poll'])

    def diagnose(self, k, terminal):
        """The stop cause, from the attempt's own records; raises Stop for everything the rules do not cover."""
        job, out = self.job(k), self.runs / self.ident(k)
        if 'error' in terminal or not (job / 'training.json').is_file():
            raise Stop('other_cause', why='the launcher ended before training started', terminal=terminal)
        native = sorted((out / 'runs').iterdir()) if (out / 'runs').is_dir() else []
        stderr = (job / 'stderr.log').read_bytes().decode('utf-8', 'replace') if (job / 'stderr.log').is_file() else ''
        seen = {'terminal': terminal, 'stderr_tail': stderr[-1500:]}
        if len(native) != 1:
            raise Stop('other_cause', why='no single run directory', found=len(native), **seen)
        events_path = native[0] / 'run_events.jsonl'
        failed = [e for e in rows(events_path) if e.get('kind') == 'run_failed']
        if len(failed) != 1:
            raise Stop('other_cause', why='no single run_failed event', found=len(failed), **seen)
        e, stepped = failed[0], first_row(native[0] / 'step_log_rank0.jsonl') is not None
        if e['type'] == 'AcceleratorError' and 'launch timed out' in e['message'] and 'launch timed out' in stderr:
            cause = TIMEOUT
        elif (e['type'] == 'OutOfMemoryError' and 'CUDA out of memory' in e['message'] and 'CUDA out of memory' in stderr
              and e.get('last_complete_checkpoint') is None and not stepped):
            cause = OOM
        else:
            raise Stop('other_cause', why='outside the two causes of the rule', run_failed=e, first_batch_done=stepped, **seen)
        files = {'terminal': job / 'terminal.json', 'events': events_path, 'stderr': job / 'stderr.log'}
        return cause, e, dict({n: {'path': str(p), 'sha256': sha(p)} for n, p in files.items()}, run_failed=e, rc=terminal.get('rc'),
                              ended_at=terminal.get('time'), first_batch_done=stepped)

    def choose_origin(self, k, failure):
        out = self.runs / self.ident(k)
        done = [r for r in rows(out / 'RUN_LINEAGE.jsonl') if r['kind'] == 'checkpoint_complete']
        last = failure.get('last_complete_checkpoint')
        files = sorted(p.name for p in (out / 'checkpoints').iterdir()) if (out / 'checkpoints').is_dir() else []
        known = [Path(r['checkpoint_path']).name for r in done]
        extra = [n for n in files if n not in known and n not in [x + '.tensor_digests.json' for x in known]]
        if extra:
            raise Stop('last_checkpoint_not_archived', why='checkpoint files without a completion line', files=extra)
        if last is None:
            if done:
                raise Stop('records_disagree', why='run_failed names no checkpoint, the lineage has some', lineage=len(done))
            if self.origin is None:
                raise Stop('no_checkpoint', why='the first attempt ended before its first checkpoint; a fresh rerun is not for this program')
            return dict(self.origin)
        row = done[-1] if done else {}
        if any(row.get(x) != last.get(x) for x in ('checkpoint_path', 'checkpoint_sha256', 'epoch', 'global_step')):
            raise Stop('records_disagree', why='last checkpoint of run_failed and lineage differ', run_failed=last, lineage=row)
        if not 1 <= row['epoch'] < self.f['target_epochs']:
            raise Stop('records_disagree', why='epoch outside the plan', epoch=row['epoch'])
        return {x: row[x] for x in ('checkpoint_path', 'checkpoint_sha256', 'epoch', 'global_step', 'run_id', 'root_id', 'branch_id')}

    def archived(self, origin):
        """The copy on the lab drive, read back in full: same bytes as the completion line, same tensor receipt on both sides."""
        ck = Path(origin['checkpoint_path'])
        logs = sorted((ck.parent.parent / 'runs').glob('*/run_events.jsonl'))
        events = [e for p in logs for e in rows(p) if e.get('kind') == 'checkpoint_replica' and e.get('epoch') == origin['epoch']]
        local = Path(str(ck) + '.tensor_digests.json')
        if len(events) != 1 or not local.is_file():
            raise Stop('last_checkpoint_not_archived', why='no single archive event with a receipt', events=len(events), receipt=local.is_file(), checkpoint=str(ck))
        receipt = read(local)
        rep = Path(receipt['replica'])
        remote = Path(str(rep) + '.tensor_digests.json')
        if events[0]['checkpoint_replica'] != str(rep) or receipt['checkpoint'] != str(ck) or Path(self.f['nas']) not in rep.parents:
            raise Stop('last_checkpoint_not_archived', why='receipt names other files', receipt={x: receipt[x] for x in ('checkpoint', 'replica')})
        if not rep.is_file() or not remote.is_file() or remote.read_bytes() != local.read_bytes():
            raise Stop('last_checkpoint_not_archived', why='replica or its receipt absent or different', replica=str(rep))
        got = {'local': sha(ck), 'replica': sha(rep)}
        if set(got.values()) != {origin['checkpoint_sha256']}:
            raise Stop('last_checkpoint_not_archived', why='bytes differ from the completion line', got=got, want=origin['checkpoint_sha256'])
        return {'replica': str(rep), 'sha256': got['replica'], 'bytes': rep.stat().st_size}

    # ---- one resume
    def resume(self, k, cause, evidence, origin):
        n = k + 1
        used = len(list(self.state.glob('claim_a*.json')))
        if used >= self.f['max_resumes']:
            raise Stop('resume_limit_reached', used=used, limit=self.f['max_resumes'], cause=cause)
        self.wait('NAS', lambda: (self.nas_ok(), 'lab drive mounted and writable'))
        proof = self.archived(origin)
        card = self.wait('CARD', self.card_idle, need=2)
        live = self.seed_processes(k)
        if live:
            raise Stop('seed_process_alive', processes=live)
        if (self.ctrl / 'controlled_stop.json').exists():
            raise Stop('controlled_stop_pending')
        folder, claim = self.ctrl / ('resume_a%04d' % n), self.state / ('claim_a%04d.json' % n)
        taken = [str(p) for p in (folder, self.job(n), self.runs / self.ident(n), claim) if os.path.lexists(p)]
        if taken:
            raise Stop('next_attempt_already_exists', found=taken)
        with open(claim, 'x') as h:
            json.dump({'t': now(), 'attempt': self.ident(n), 'cause': cause, 'origin': origin}, h, sort_keys=True)
        folder.mkdir(mode=0o700)
        with open(folder / 'order.json', 'x') as h:
            json.dump({'facts': self.f, 'attempt': n, 'failed_attempt': k, 'cause': cause, 'evidence': evidence, 'origin': origin, 'archive': proof, 'card': card,
                       'parent_config': self.config, 'resume_number': used + 1, 'written_at': now()}, h, sort_keys=True, ensure_ascii=False, indent=1)
        self.record('stop_cause_before_resume', failed_attempt=self.ident(k), new_attempt=self.ident(n), cause=cause, evidence=evidence, origin=origin,
                    archive=proof, resume_number=used + 1, limit=self.f['max_resumes'])
        self.log('CLAIMED', attempt=self.ident(n), cause=cause, resume_number=used + 1)
        env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1')
        p = subprocess.run([self.f['python'], '-B', self.f['derive'], '--order', str(folder / 'order.json')], capture_output=True, text=True, env=env, cwd=folder, timeout=3600)
        (folder / 'derive_out.txt').write_text(p.stdout + '\n--- stderr\n' + p.stderr)
        line = [x for x in p.stdout.splitlines() if x.startswith('DERIVED ')]
        if p.returncode or len(line) != 1:
            raise Stop('derivation_refused', rc=p.returncode, tail=(p.stdout + p.stderr)[-1500:])
        d = json.loads(line[0][8:])
        if sha(d['config']['path']) != d['config']['sha256']:
            raise Stop('derivation_refused', why='configuration digest differs')
        launcher = folder / ('launch_%s_a%04d.py' % (self.f['ss'], n))
        launcher.write_text(render_launcher(Path(self.f['launcher']).read_text(encoding='utf-8'), self.f, n, d['config']['path'], d['config']['sha256'], origin), encoding='utf-8')
        live, (idle, card) = self.seed_processes(k), self.card_idle()
        if live or not idle:
            raise Stop('changed_before_launch', processes=live, card=card)
        p = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', str(launcher), 'submit'], capture_output=True, text=True, cwd=self.ctrl, timeout=120)
        self.log('SUBMITTED', attempt=self.ident(n), rc=p.returncode, out=p.stdout[-400:], err=p.stderr[-400:], launcher_sha256=sha(launcher), config_sha256=d['config']['sha256'])
        self.record('resume_submitted', attempt=self.ident(n), rc=p.returncode, launcher_sha256=sha(launcher), config=d['config'], checks=d['checks'])
        if p.returncode:
            raise Stop('launcher_submit_failed', rc=p.returncode, err=p.stderr[-800:])
        self.origin, self.config = origin, d['config']
        self.first_step(n, origin)
        return n

    def first_step(self, n, origin):
        out, end = self.runs / self.ident(n) / 'runs', time.time() + self.f['first_step_wait']
        while time.time() < end:
            ended = (self.job(n) / 'terminal.json').is_file()
            for p in (out.glob('*/step_log_rank0.jsonl') if out.is_dir() else []):
                r = first_row(p)
                if r is not None:
                    good = r['epoch'] == origin['epoch'] + 1 and r['global_step'] == origin['global_step']
                    seen = {x: r[x] for x in ('epoch', 'global_step', 'batch_idx')}
                    self.log('RESUME_VERIFIED' if good else 'FIRST_STEP_UNEXPECTED', attempt=self.ident(n), first_step=seen, origin_epoch=origin['epoch'], origin_step=origin['global_step'])
                    self.record('resume_first_step', attempt=self.ident(n), as_expected=good, first_step=seen)
                    return
            if ended:
                break
            time.sleep(self.f['poll'])
        self.log('FIRST_STEP_NOT_SEEN', attempt=self.ident(n))

    def run(self):
        k = self.f['first_attempt']
        self.log('START', facts_sha256=self.facts_sha, program_sha256=sha(__file__), argv=sys.argv, attempt=self.ident(k), limit=self.f['max_resumes'])
        try:
            if list(self.state.glob('claim_a*.json')) or (self.state / 'WATCH_DONE.json').exists():
                raise Stop('state_not_fresh', why='an earlier watcher of this seed resumed or ended here; a person decides')
            while True:
                terminal = self.wait_attempt(k)
                if terminal.get('rc') == 0:
                    ends = sorted((self.runs / self.ident(k) / 'runs').glob('*/run_end_record.json'))
                    r = read(ends[0]) if len(ends) == 1 else {}
                    if r.get('completed_epochs') == r.get('target_epochs') == self.f['target_epochs']:
                        return self.final('TRAINED', attempt=self.ident(k), end_record=str(ends[0]), last_checkpoint=r['last_complete_checkpoint'])
                    raise Stop('ended_before_the_target', terminal=terminal, completed=r.get('completed_epochs'))
                self.log('ATTEMPT_ENDED', attempt=self.ident(k), terminal=terminal)
                cause, failure, evidence = self.diagnose(k, terminal)
                end = time.time() + self.f['exit_wait']
                while self.seed_processes(k):
                    if time.time() > end:
                        raise Stop('seed_process_alive', cause=cause, processes=self.seed_processes(k))
                    time.sleep(self.f['poll'])
                origin = self.choose_origin(k, failure)
                self.log('RULE_APPLIES', attempt=self.ident(k), cause=cause, origin=origin)
                k = self.resume(k, cause, evidence, origin)
        except Stop as s:
            if s.code == 'stopped_by_file':
                return self.final('STOPPED_BY_FILE')
            self.record('stopped_no_resume', attempt=self.ident(k), reason=s.code, seen=s.seen)
            return self.final('REPORT', reason=s.code, attempt=self.ident(k), seen=s.seen)
        except Exception as e:
            self.record('watcher_error', attempt=self.ident(k), error=repr(e))
            return self.final('REPORT', reason='watcher_error', attempt=self.ident(k), error=repr(e))


def bindings(f):
    """Everything the program will rely on, by digest; empty when all hold."""
    bad = [n for n in ('launcher', 'config', 'derive') if not Path(f[n]).is_file() or sha(f[n]) != f[n + '_sha256']]
    for n, h in f['entry_resume_sha256'].items():
        p = Path(f['entry_resume']) / n
        if not p.is_file() or sha(p) != h:
            bad.append('entry_resume/' + n)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--facts', required=True)
    ap.add_argument('--facts-sha256', required=True)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    if sha(a.facts) != a.facts_sha256:
        sys.exit('REFUSED: facts digest differs')
    f = read(a.facts)
    bad = bindings(f)
    if bad:
        sys.exit('REFUSED: bindings differ: %s' % bad)
    if a.check:
        origin = {'checkpoint_path': '/x/epoch=001-b.ckpt', 'checkpoint_sha256': '0' * 64, 'run_id': 'r', 'root_id': 'o'}
        w, doc, text = Watcher(f, a.facts_sha256), read(f['config']), Path(f['launcher']).read_text(encoding='utf-8')
        trial = {n: render_launcher(text, f, n, '/x/c.json', '1' * 64, origin) for n in range(f['first_attempt'] + 1, f['first_attempt'] + 1 + f['max_resumes'])}
        same = (doc['mtr']['replica']['path'] == f['nas'] and doc['mtr']['replica']['mount'] == f['nas_mount'] and doc['fields']['seed']['value'] == f['seed']
                and doc['fields']['output_dir']['value'] == str(w.runs / w.ident(f['first_attempt'])) and "UUID = '%s'" % f['gpu_uuid'] in text)
        print('CHECK ' + json.dumps({'seed': f['seed'], 'bindings': 'all equal', 'launchers_rendered': sorted(trial), 'nas_ok': w.nas_ok(), 'paths_equal_config': same,
                                     'card_query': w.card_idle()[1], 'seed_processes': w.seed_processes(f['first_attempt'])}, sort_keys=True))
        return 0
    rel = Path(f['control']) / ('RELEASE_RESUME_S%s.json' % f['ss'])
    r = read(rel) if rel.is_file() else {}
    if not (r.get('schema') == 'cl1017-21-mtr-resume-release-v1' and r.get('seed') == f['seed'] and r.get('program_sha256') == sha(__file__)
            and r.get('facts_sha256') == a.facts_sha256 and len(str(r.get('release_doc_sha256', ''))) == 64):
        sys.exit('REFUSED: no release file naming this program and these facts')
    os.makedirs(f['state'], exist_ok=True)
    lock = open(os.path.join(f['state'], 'lock'), 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit('REFUSED: another watcher of this seed holds the lock')
    return Watcher(f, a.facts_sha256).run()


if __name__ == '__main__':
    sys.exit(main())
