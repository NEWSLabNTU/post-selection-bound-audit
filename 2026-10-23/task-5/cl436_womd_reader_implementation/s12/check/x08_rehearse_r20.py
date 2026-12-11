"""CL436 supplement 12, CL604: stand-in rehearsal of remote/r20_state_part3_oneshot.sh on this machine, on the fake trees
that x07 left (A: part 3 done; C: part 3 stopped at capacity; D: part 3 not started). Git bash runs r20 with R_OVERRIDE.
Added by this script, because no ssh wrapper and no Linux ps run here: the wrapper's last line '[ssh_log] #0 host=local
rc=0'; for D only, one process-table line naming tests_s12b/master33_part3.sh, so that D stands for a run in progress.

  python -B x08_rehearse_r20.py X07_SCRATCH
"""
import hashlib
import os
import pathlib
import subprocess
import sys

S = pathlib.Path(__file__).resolve().parent.parent
base = pathlib.Path(sys.argv[1])
r20 = S / 'remote/r20_state_part3_oneshot.sh'
print('r20', hashlib.sha256(r20.read_bytes()).hexdigest())
for case, name in (('A', 'X08_r20_on_A_done.txt'), ('C', 'X08_r20_on_C_stopped.txt'), ('D', 'X08_r20_on_D_running.txt')):
    out = S / 'records' / name
    assert not out.exists()
    p = subprocess.run(['C:/Program Files/Git/usr/bin/bash.exe', r20.as_posix()], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, env=dict(os.environ, R_OVERRIDE=(base / case / 'R').as_posix()), timeout=120)
    text = p.stdout.decode('utf-8', 'replace')
    if case == 'D':
        text = text.replace('== process table of this account\n',
                            '== process table of this account\n 999 1 60 19 4000 bash /x/tests_s12b/master33_part3.sh /x /py\n')
    text += '\n[ssh_log] #0 host=local rc=0\n'
    with open(str(out), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(case, 'bash rc', p.returncode, out.name, hashlib.sha256(out.read_bytes()).hexdigest())
