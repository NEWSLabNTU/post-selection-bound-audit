"""CL1103 supplement 01, point 2: tonight's real stop of seed 08, read-only, BEFORE the card is given away.  Prints each item with what it must be and why.
 1 exit: terminal.json rc 12 (train_entry.py EXIT_CONTROLLED_STOP = 12), no error, the process is gone
 2 checkpoint: one completed epoch, global step 2758 (11029 batches in groups of 4, rounded up); the digest in the run's own lineage line = file = lab-drive copy
 3 stop records: run_end_record controlled_stopped after epoch 1 of 40; exactly one effective controlled_stop_accepted naming the request placed at 19:31:44
   (0b8b2357...); no run_failed; no attempt a0002 exists (nothing restarted it)
 4 GPU0: no compute process, at most 64 MiB in use (the launcher's own admission limit), the same MIG device listed
usage: /usr/bin/python3 -I -S -B check_stop08.py [--root R] [--nas N]      (the two options: rehearsal only)"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ID, REQUEST = 'cl829-mtr-nuplan-s20261008', '0b8b23570463afc1134166606989b711ba0b3f21aa9790703b0c5495ee1ab2b1'
GPU, MIG = 'GPU-d675772b-2b14-5155-8855-14786b425f58', 'MIG 7g.40gb     Device  0: (UUID: MIG-1f985427-c4d5-5325-8248-9d6294931ce8)'
ap = argparse.ArgumentParser()
ap.add_argument('--root', type=Path, default=Path('/tmp3/thsxw_mtr_formal'))
ap.add_argument('--nas', type=Path, default=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008'))
a = ap.parse_args()
bad = []


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def rows(p):
    return [json.loads(x) for x in Path(p).read_bytes().splitlines() if x.strip()]


def item(name, good, seen):
    print('%s  %-34s %s' % ('PASS' if good else 'FAIL', name, json.dumps(seen, ensure_ascii=False, sort_keys=True)), flush=True)
    bad.extend([] if good else [name])


ctrl, run = a.root / 'control' / ID, a.root / 'runs' / (ID + '-a0001')
job = ctrl / ('runner-' + ID + '-a0001')
if not (job / 'terminal.json').is_file():
    sys.exit('NOT_ENDED: no terminal.json yet; nothing judged')
t, p = json.loads((job / 'terminal.json').read_bytes()), json.loads((job / 'training.json').read_bytes())
stat = Path('/proc/%d/stat' % p['pid'])
alive = stat.is_file() and stat.read_text().rsplit(')', 1)[1].split()[19] == str(p['start_ticks'])
item('1 exit code 12, process gone', t.get('rc') == 12 and 'error' not in t and not alive, {'rc': t.get('rc'), 'ended': t.get('time'), 'alive': alive})
done = [r for r in rows(run / 'RUN_LINEAGE.jsonl') if r.get('checkpoint_path')]
r = done[-1] if done else {}
ck = Path(r.get('checkpoint_path', '/none'))
copy = a.nas / (ck.name + '.replica')
three = {'lineage': r.get('checkpoint_sha256'), 'file': sha(ck) if ck.is_file() else None, 'lab_drive': sha(copy) if copy.is_file() else None}
item('2 checkpoint, three digests', len(done) == 1 and r.get('epoch') == 1 and r.get('global_step') == 2758 and None not in three.values() and len(set(three.values())) == 1,
     dict(three, epoch=r.get('epoch'), global_step=r.get('global_step'), checkpoint=str(ck), copy=str(copy)))
native = sorted((run / 'runs').iterdir())
end = json.loads((native[0] / 'run_end_record.json').read_bytes()) if len(native) == 1 and (native[0] / 'run_end_record.json').is_file() else {}
events = rows(native[0] / 'run_events.jsonl')
took = [e for e in events if e.get('kind') == 'controlled_stop_accepted']
item('3 stop records', end.get('terminal_state') == 'controlled_stopped' and end.get('completed_epochs') == 1 and end.get('target_epochs') == 40 and len(took) == 1
     and took[0].get('effective') is True and took[0].get('epoch') == 1 and took[0].get('content_sha256') == REQUEST and not any(e.get('kind') == 'run_failed' for e in events),
     {'state': end.get('terminal_state'), 'epochs': [end.get('completed_epochs'), end.get('target_epochs')], 'accepted': [e.get('content_sha256') for e in took], 'runs': len(native)})
later = sorted(x.name for x in list(ctrl.glob('runner-*')) + list(ctrl.glob('resume_a*')) + list((a.root / 'runs').glob(ID + '-a*')) if not x.name.endswith('-a0001'))
item('3 nothing restarted it', not later, later)
ask = lambda *q: subprocess.run(['nvidia-smi'] + list(q), capture_output=True, text=True, timeout=60).stdout.strip()
apps = ask('-i', GPU, '--query-compute-apps=pid', '--format=csv,noheader').split()
used = ask('-i', GPU, '--query-gpu=memory.used,utilization.gpu', '--format=csv,noheader,nounits').split(',')[0].strip()
item('4 GPU0 empty, MIG unchanged', not apps and used.isdigit() and int(used) <= 64 and MIG in ask('-L'), {'processes': apps, 'used_mib': used, 'mig_listed': MIG in ask('-L')})
print('RESULT: %s (5 rows)%s' % ('PASS' if not bad else 'FAIL', '' if not bad else ' ' + '; '.join(bad)))
sys.exit(bool(bad))
