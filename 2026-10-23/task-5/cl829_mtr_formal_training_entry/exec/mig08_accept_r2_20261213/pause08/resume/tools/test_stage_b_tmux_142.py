"""CL1110 section 4, point 1: the whole step-B script as the builder r3 writes it, run on 142 inside the rehearsal folder.  CPU only.
Real: the builder, the script it writes (paths moved into the folder, the last pause shortened), tmux (a server of its own socket folder), the resume
program and the armed program.  Stand-in: release, owner's words, card, lab drive, training (as in rehearse_after_stop_r2.py).
start: builds the case, runs the script, runs it a second time (must be refused).  read: after the SSH connection that started it has closed.
usage: /usr/bin/python3 -I -S -B test_stage_b_tmux_142.py start|read --exec EXEC_FOLDER --work NEW_DIR"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('what', choices=('start', 'read'))
ap.add_argument('--exec', type=Path, required=True)
ap.add_argument('--work', type=Path, required=True)
a = ap.parse_args()
sys.path[:0] = [str(a.exec / 'mig08_accept_r2_20261213/pause08/resume/tools'), str(a.exec / 'mtr0708_autoresume_20261212/entry_bound_142')]
import rehearse_after_stop_r2 as base
bad = []


def row(name, good, seen=''):
    print('%s  %-34s %s' % ('PASS' if good else 'FAIL', name, seen), flush=True)
    bad.extend([] if good else [name])


c = a.work / 'stop_then_resume'
log, state = c / 'tmp3/mtr0708_resume/state_08_r2/watch.log', c / 'tmp3/mtr0708_resume/state_08_r2'
if a.what == 'start':
    if os.path.lexists(a.work) or not a.work.name.startswith('cl1103_rehearsal_'):
        sys.exit('REFUSED: the work folder must be new and named cl1103_rehearsal_*')
    a.work.mkdir()
    case = base.Case(a.exec, a.work, 'stop_then_resume')
    case.build()
    f = json.loads(Path(case.facts['path']).read_bytes())
    f.update(poll=12.0, heartbeat=12.0)          # slow polls, so that the resume happens after this connection has closed
    base.dump(case.facts['path'], f)
    os.rename(case.ctrl / 'RELEASE_RESUME_AFTER_STOP_S08.json', c / 'release_of_the_other_rehearsal.json')
    shutil.copyfile(HERE / 'build_stage_b_r3.py', case.p2 / 'tools/build_stage_b_r3.py')
    names = sorted(str(p.relative_to(case.p2)) for p in case.p2.rglob('*') if p.is_file())
    (case.p2 / 'SUMS.sha256').write_text(''.join('%s  %s\n' % (base.sha(case.p2 / n), n) for n in names))
    d = c / 'docs'
    d.mkdir()
    (d / 'doc.md').write_text('stand-in release %s %s\n' % (base.sha(case.p2 / 'tools/resume_after_stop_142.py'), base.sha(case.facts['path'])))
    (d / 'receipt.txt').write_text('%s\nRESULT: PASS\n' % base.sha(d / 'doc.md'))
    (d / 'record.md').write_text('stand-in words')
    words = {k: {'words': 'stand-in words', 'said_at': 'rehearsal', 'record': str(d / 'record.md'), 'record_sha256': base.sha(d / 'record.md')} for k in ('card_returned', 'restart_basis')}
    base.dump(d / 'words.json', words)
    r = subprocess.run(['/usr/bin/python3', '-I', '-S', '-B', str(case.p2 / 'tools/build_stage_b_r3.py'), str(d / 'doc.md'), base.sha(d / 'doc.md'), str(d / 'receipt.txt'), str(d / 'words.json'), str(d / 'b.sh')],
                       capture_output=True, text=True)
    text = (d / 'b.sh').read_text()
    assert text.count('\nsleep 80\n') == 1 and text.count('/tmp3/thsxw_mtr_formal') == 1
    (d / 'b_moved.sh').write_text(case.moved(text).replace('\nsleep 80\n', '\nsleep 1\n'))
    (c / 'sock').mkdir(mode=0o700)
    env = dict(os.environ, PATH=str(c / 'bin') + ':/usr/bin:/bin', OMP_NUM_THREADS='1', PYTHONPATH=str(c / 'pylib'), TMUX_TMPDIR=str(c / 'sock'), CUDA_VISIBLE_DEVICES='')
    one = subprocess.run(['/usr/bin/bash', str(d / 'b_moved.sh')], env=env, capture_output=True, text=True, timeout=120)
    print(one.stdout[-3500:] + one.stderr[-600:])
    row('the script ran to its end', one.returncode == 0 and 'WATCHER_IN_TMUX_OK' in one.stdout and one.stdout.rstrip().endswith('STAGE_B_DONE'), one.returncode)
    two = subprocess.run(['/usr/bin/bash', str(d / 'b_moved.sh')], env=env, capture_output=True, text=True, timeout=120)
    row('a second run is refused', two.returncode != 0 and 'WATCHER_PID' not in two.stdout, two.returncode)
    pid = [x.split()[1] for x in one.stdout.splitlines() if x.startswith('WATCHER_PID ')]
    (c / 'pid').write_text(''.join(pid))
    row('nothing resumed yet', not list((c / 'tmp3/control').glob('*/runner-*a0002')))
else:
    rows = base.rows(log)
    done = json.loads((state / 'WATCH_DONE.json').read_bytes()) if (state / 'WATCH_DONE.json').is_file() else {}
    for x in rows:
        print(x['t'], x['pid'], x['event'])
    row('one process wrote the whole log', {str(x['pid']) for x in rows} == {(c / 'pid').read_text()}, (c / 'pid').read_text())
    row('resumed after the connection closed', sum(x['event'] == 'RESUME_VERIFIED' for x in rows) == 1 and done.get('outcome') == 'TRAINED', done.get('outcome'))
    left = subprocess.run(['tmux', 'ls'], env=dict(os.environ, TMUX_TMPDIR=str(c / 'sock')), capture_output=True, text=True)
    row('the session ended by itself', left.returncode != 0, (left.stdout + left.stderr).strip()[:120])
print('RESULT: %s (3 rows)' % ('FAIL' if bad else 'PASS'))
sys.exit(bool(bad))
