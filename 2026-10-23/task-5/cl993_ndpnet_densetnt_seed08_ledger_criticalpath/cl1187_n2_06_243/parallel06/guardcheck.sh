set -eu
python3 -IB - <<'PY'
"""Only the approved sleeping switch may be retired."""
import os,sys,signal,subprocess,time
from pathlib import Path
J=Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243')
W=J/'switch_n2_06'
P=Path('/proc')
pid=2855142
fd=os.pidfd_open(pid)
def cmd(p):
    return (P/str(p)/'cmdline').read_bytes().decode().rstrip('\0').split('\0')
def pane(name):
    return subprocess.check_output(['tmux','list-panes','-t','='+name+':','-F','#{pane_pid} #{pane_dead}'],text=True).strip()
def check():
    assert __debug__ and (P/str(pid)).stat().st_uid==os.getuid()
    assert pane('cl1187_switch')=='2855135 0' and pane('cl1180_n1')=='2288320 0'
    assert (P/str(pid)/'stat').read_text().split()[3]=='2855135'
    assert cmd(pid)==['bash',str(W/'switch_n2_06.sh')]
    assert cmd(2288322)[1:]==['-B',str(J/'code/runner.py'),str(J/'code/config_N1_02.json')]
    kids=(P/str(pid)/'task'/str(pid)/'children').read_text().split()
    assert len(kids)==1 and cmd(kids[0])==['sleep','60']
    log=(J/'switch_n2_06.log').read_text().splitlines()
    assert 'pid 2855142 ' in log[0] and ' WAIT_N1 ' in log[-1]
    assert not any((J/n).exists() for n in ['totals/N1_20261006.json','totals/N2_20261006.json','YIELD','switch_n2_06/START_OK','job_N2_06.log'])
    assert len(list((J/'done').glob('N1_20261006_*'))) < 47
    assert not any(list((J/n).glob('*N2_20261006*')) for n in ('checks','runs','done'))
    for d in P.iterdir():
        if not d.name.isdigit():continue
        try:a=cmd(d.name)
        except (OSError,UnicodeError):continue
        if str(J/'code/n0_ledger_r5.py') in a:
            assert (d/'stat').read_text().split()[3]=='2288322' and a[a.index('--arms')+1]=='N1:0'
        assert str(W/'config_N2_06.json') not in a
    print('VERIFIED WAIT_N1',pid,'sleep only',flush=True)
check()
if sys.argv[1:]==['retire']:
    signal.pidfd_send_signal(fd,signal.SIGTERM)
    for i in range(75):
        if not (P/str(pid)).exists() and subprocess.run(['tmux','has-session','-t','=cl1187_switch'],stderr=subprocess.DEVNULL).returncode==1:break
        time.sleep(1)
    else:raise SystemExit('switch has not exited')
    assert pane('cl1180_n1')=='2288320 0'
    print('RETIRED WAIT_N1 ONLY',pid,flush=True)

PY
date -Is
