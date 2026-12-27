"""PC, read only. Looks at the 142 chain log and at the PC driver, and ends when there is something to report.
usage: python watch_chain.py PUMP.json PC_DRIVER_PID SKIP_LINES [MINUTES]
Ends on: a new START / CHILD / CHAIN line after the first SKIP_LINES event lines, the PC driver gone, or MINUTES passed."""
import ctypes
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pump

P = pump.Pump(sys.argv[1])
P.req = P.req / 'chain_watch'
P.req.mkdir(exist_ok=True)
pid, skip = int(sys.argv[2]), int(sys.argv[3])
minutes = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
R = P.c['root']['142']
TEXT = ("echo \"TMUX $(tmux ls 2>/dev/null | grep -c %s_chain)\"\ncat %s/service/ex/chain.*.log | sed 's/^/LOG /'\n"
        "echo \"FREE $(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)\"\n"
        "echo \"PIDS $(pgrep -u thsxw -f '%s/service/phase142.py s2026' | tr '\\n' ' ')\"\necho SEEN\n" % (P.c['tag'], R, R))


def alive():
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, pid)
    code = ctypes.c_ulong()
    ok = bool(h) and k.GetExitCodeProcess(h, ctypes.byref(code)) and code.value == 259
    if h:
        k.CloseHandle(h)
    return ok


t0 = time.time()
while True:
    out = P.until('142', TEXT, 'chain', 'SEEN', hours=12).splitlines()
    log = [x[4:] for x in out if x.startswith('LOG ')]
    events = [x for x in log if x.startswith(('START', 'CHILD', 'CHAIN'))]
    why = 'new chain event' if len(events) > skip else 'PC driver is gone' if not alive() else \
          'no change for %.0f minutes' % minutes if time.time() - t0 > minutes * 60 else None
    if why:
        print(time.strftime('%F %T'), why)
        print('\n'.join(log[-12:]))
        print('\n'.join(x for x in out if x.startswith(('TMUX', 'FREE', 'PIDS'))))
        print('event lines', len(events))
        break
    time.sleep(60)
