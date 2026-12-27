"""PC. usage: python trace_start.py pre | go
pre  on 142: the made-up files under the same strace command, and a 2 GB hold on card 0 under it (no permit, no record)
go   the unchanged runner's chain under strace in tmux. It keeps receive_history, runs 06, and chain.cancel, made on the host
     after 06 took its memory block, ends the chain before 07."""
import sys
from pathlib import Path
EXEC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EXEC / 'prog'))
import pump
P = pump.Pump(EXEC / 'walk/walk03/pump_r3.json')
R, PY = P.c['root']['142'], P.c['python']['142']
assert R == '/tmp3/thsxw_wf/wf1206_walk_03'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
ST = ('/usr/bin/strace --seccomp-bpf -f -ff -y -s 4096 -e signal=none '
      '-e trace=?open,?openat,?openat2,?creat,?open_by_handle_at,?execve,?execveat,?io_uring_setup -o %s/t ')
code = (EXEC / 'checks/trace_side.py').read_bytes().hex()
code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
if sys.argv[1] == 'pre':
    text = '''umask 077
T=%(R)s/w5trace
mkdir $T $T/neg_trace $T/gpu_trace
xxd -r -p > $T/trace_side.py <<'E'
%(code)s
E
sha256sum $T/trace_side.py
export CUDA_VISIBLE_DEVICES=
%(PY)s -I -B $T/trace_side.py neg_make $T/neg
%(neg)s %(PY)s -I -B $T/trace_side.py neg_open $T/neg; echo "NEG rc $?"
%(PY)s -I -B $T/trace_side.py read $T/neg_trace
CUDA_VISIBLE_DEVICES=%(MIG)s %(gpu)s %(PY)s -I -B %(R)s/service/phase142.py try_hold 2000000000 | sed 's/^JSON/GPU/'; echo "GPU rc $?"
%(PY)s -I -B $T/trace_side.py read $T/gpu_trace | sed 's/^JSON/GPUTRACE/' | cut -c1-900
''' % dict(R=R, PY=PY, MIG=MIG, code=code, neg=ST % '$T/neg_trace', gpu=ST % '$T/gpu_trace')
    out = P.sh('142', text, 'trace_pre', 400)
    print(out)
else:
    log = R + '/service/ex/chain.traced.log'
    text = '''umask 077
if mkdir %(R)s/w5trace/forward 2>/dev/null; then
tmux new-session -d -s walk03_traced "umask 077; CUDA_VISIBLE_DEVICES= %(st)s %(PY)s -I -B %(R)s/service/phase142.py chain 2>&1 | tee %(log)s"
tmux new-session -d -s walk03_stop "until grep -q '^HOLD' %(log)s; do sleep 5; done; touch %(R)s/service/ex/chain.cancel; date"
fi
sleep 8; tmux ls; cat %(log)s; echo STARTED
''' % dict(R=R, PY=PY, st=ST % (R + '/w5trace/forward'), log=log)
    print(P.until('142', text, 'trace_go', 'STARTED'))
