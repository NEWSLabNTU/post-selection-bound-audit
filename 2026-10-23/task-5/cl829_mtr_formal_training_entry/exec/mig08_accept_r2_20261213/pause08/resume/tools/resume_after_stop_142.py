"""Resume seed 08 of MTR nuPlan after the controlled stop its owner asked for (the lab needed GPU0), then keep watching it; dispatch CL1103.
Everything else is the armed program auto_resume_142.py, imported unchanged by digest: the archive read-back, the idle-card wait, the claim,
derive_resume.py with the entry's own checks, the launcher rendering, the first-step check, and the two automatic stop causes for later attempts.
Added here: one more cause, valid for exactly one named attempt; the MIG layout in the card check; a release that quotes the owner's words on two
points (the card is back; giving the card to the lab is an approved restart basis); a dry run.  The planned resume uses one of the seed's max_resumes.  Sends no signal.
usage: /usr/bin/python3 -I -S -B resume_after_stop_142.py --facts F --facts-sha256 H --check | --dry NEW_DIR | (nothing: resume and watch; needs the release file)
  --check  read-only: bindings, records of the stop, archive copy not read
  --dry    the same production path up to the launcher file, inside NEW_DIR; no claim, no run record, no launch; CPU only"""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

CAUSE = 'controlled_stop_requested_by_owner'
SCHEMA = 'cl1103-mtr-resume-after-stop-release-v1'
DRY_END = 'the dry run ends here, before any launch'
OWNER_POINTS = ('card_returned', 'restart_basis')


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_base(f):
    if digest(f['base_program']) != f['base_program_sha256']:
        sys.exit('REFUSED: the armed program differs')
    spec = importlib.util.spec_from_file_location('auto_resume_142_base', f['base_program'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def make(base):
    Stop, read, rows, sha = base.Stop, base.read, base.rows, base.sha

    class PlannedWatcher(base.Watcher):
        owner_words = None   # from the release: {point: {'words', 'said_at', 'record_sha256'}} for every point in OWNER_POINTS

        def diagnose(self, k, terminal):
            p = self.f['planned_stop']
            if k != p['attempt']:
                return super().diagnose(k, terminal)
            job, out = self.ctrl / ('runner-' + self.ident(k)), self.runs / self.ident(k)
            native = sorted((out / 'runs').iterdir()) if (out / 'runs').is_dir() else []
            if len(native) != 1 or 'error' in terminal or not (job / 'training.json').is_file() or not (native[0] / 'run_end_record.json').is_file():
                raise Stop('other_cause', why='no end record of a single run', terminal=terminal, runs=len(native))
            events_path, end_path = native[0] / 'run_events.jsonl', native[0] / 'run_end_record.json'
            end, kept, events = read(end_path), Path(p['request_kept_at']), rows(events_path)
            accepted = [e for e in events if e.get('kind') == 'controlled_stop_accepted']
            want = {'terminal_state': 'controlled_stopped', 'completed_epochs': p['epoch'], 'target_epochs': self.f['target_epochs'], 'start_epoch': 0, 'run_identity': self.ident(k)}
            wrong = {n: end.get(n) for n, x in want.items() if end.get(n) != x}
            bad = []
            if terminal.get('rc') != 12 or wrong or any(e.get('kind') == 'run_failed' for e in events):
                bad.append('not a controlled stop after epoch %d: rc %r, %r' % (p['epoch'], terminal.get('rc'), wrong))
            if len(accepted) != 1 or accepted[0].get('effective') is not True or accepted[0].get('epoch') != p['epoch'] or accepted[0].get('content_sha256') != p['request_sha256']:
                bad.append('the training did not accept exactly the request of the owner: %r' % accepted)
            if os.path.lexists(p['request_placed_at']) or not kept.is_file() or sha(kept) != p['request_sha256']:
                bad.append('the used request is not kept under its new name, or one is still at the old place')
            for name, b in p['evidence'].items():
                if not Path(b['path']).is_file() or sha(b['path']) != b['sha256']:
                    bad.append('evidence file differs: ' + name)
            if bad:
                raise Stop('other_cause', why='; '.join(bad), terminal=terminal)
            files = {'terminal': job / 'terminal.json', 'events': events_path, 'run_end_record': end_path, 'stop_request': kept}
            return CAUSE, end, dict({n: {'path': str(x), 'sha256': sha(x)} for n, x in files.items()}, accepted_by_the_training=accepted[0], rc=terminal['rc'],
                                    ended_at=terminal.get('time'), owner_words=self.owner_words, **p['evidence'])

        def card_idle(self):
            idle, detail = super().card_idle()
            r = subprocess.run(['nvidia-smi', '-L'], capture_output=True, text=True, timeout=60)
            if r.returncode:
                return False, 'list query rc %s' % r.returncode
            if self.f['mig_line'] not in r.stdout:
                raise Stop('mig_layout_changed', want=self.f['mig_line'], listed=r.stdout[-600:])
            return idle, detail

    class DryRun(PlannedWatcher):
        """The same resume(), with its own folder in the place of the control and state directories; the card is never free at the last check."""

        def card_idle(self):
            made = list(self.ctrl.glob('resume_a*/launch_*.py'))
            return (False, DRY_END) if made else (True, 'dry run: the card was not asked')

        def wait(self, what, test, need=1):
            ok, detail = test()
            if not ok:
                raise Stop('not_ready_' + what, detail=detail)
            return detail

    return PlannedWatcher, DryRun


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--facts', required=True)
    ap.add_argument('--facts-sha256', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--dry')
    a = ap.parse_args()
    if digest(a.facts) != a.facts_sha256:
        sys.exit('REFUSED: facts digest differs')
    f = json.loads(Path(a.facts).read_bytes())
    base = load_base(f)
    bad = base.bindings(f)
    if bad:
        sys.exit('REFUSED: bindings differ: %s' % bad)
    Planned, Dry = make(base)
    k = f['planned_stop']['attempt']
    if a.check or a.dry:
        w = (Dry if a.dry else Planned)(f, a.facts_sha256)
        if not (w.job(k) / 'terminal.json').is_file():
            sys.exit('REFUSED: attempt %s has not ended' % w.ident(k))
        try:
            cause, end, evidence = w.diagnose(k, base.read(w.job(k) / 'terminal.json'))
            origin = w.choose_origin(k, end)
            print('CHECK ' + json.dumps({'bindings': 'all equal', 'cause': cause, 'origin': origin, 'seed_processes': w.seed_processes(k), 'nas_ok': w.nas_ok()}, sort_keys=True))
            if a.check:
                return 0
            folder = Path(a.dry)
            folder.mkdir(mode=0o700)
            w.ctrl = w.state = folder
            w.resume(k, cause, evidence, origin)
        except base.Stop as s:
            if a.dry and s.code == 'changed_before_launch' and s.seen.get('card') == DRY_END:
                made = sorted(str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file())
                print('DRY_RUN_PASS ' + json.dumps({'files': made, 'launched': False}, sort_keys=True))
                return 0
            print('STOPPED ' + json.dumps({'reason': s.code, 'seen': s.seen}, sort_keys=True, ensure_ascii=False, default=str))
            return 1
        print('STOPPED the dry run went past its end')
        return 1
    rel = Path(f['control']) / 'RELEASE_RESUME_AFTER_STOP_S08.json'
    r = base.read(rel) if rel.is_file() else {}
    said = r.get('owner_words') or {}
    quoted = set(said) == set(OWNER_POINTS) and all(str(x.get('words', '')).strip() and x.get('said_at') and len(str(x.get('record_sha256', ''))) == 64 for x in said.values())
    if not (r.get('schema') == SCHEMA and r.get('seed') == f['seed'] and r.get('program_sha256') == digest(__file__) and r.get('facts_sha256') == a.facts_sha256
            and len(str(r.get('release_doc_sha256', ''))) == 64 and quoted):
        sys.exit("REFUSED: no release naming this program, these facts and the owner's words on: %s" % ', '.join(OWNER_POINTS))
    os.makedirs(f['state'], exist_ok=True)
    lock = open(os.path.join(f['state'], 'lock'), 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit('REFUSED: another watcher of this seed holds the lock')
    w = Planned(f, a.facts_sha256)
    w.owner_words = said
    w.log('RELEASED', release=r, planned_program_sha256=digest(__file__))
    return w.run()


if __name__ == '__main__':
    sys.exit(main())
