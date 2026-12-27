"""PC. Two tests on the walk root, before the formal chain may use the new phase142.py.
usage: python card_tests.py prepare | wait | hold | cancel
prepare  new release files for the walk: line 50000 (above the whole card) and line 30000
wait     chain with line 50000. Must keep waiting: tmux alive, no permit, no access for s20261007
hold     2,000,000,000 bytes on the real card. Must stay after the variable is dropped, must be gone after empty_cache
cancel   ends the waiting test chain through its own cancel file, then moves that file aside"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXEC = HERE.parent
sys.path.insert(0, str(EXEC / 'prog'))
import pump

BOX = EXEC / 'walk/walk02'
what = sys.argv[1]
bad = []


def row(name, seen, want):
    print('PASS' if seen == want else 'FAIL', name, 'observed', seen, 'expected', want, flush=True)
    if seen != want:
        bad.append(name)


if what == 'prepare':
    r = json.loads((BOX / 'release.json').read_bytes())
    c = json.loads((BOX / 'pump_r2.json').read_bytes())
    for tag, line in (('wait', 50000), ('r3', 30000)):
        with (BOX / ('release_%s.json' % tag)).open('xb') as f:
            f.write((json.dumps(dict(r, minimum_free_MiB=line), sort_keys=True, separators=(',', ':')) + '\n').encode())
        with (BOX / ('pump_%s.json' % tag)).open('xb') as f:
            f.write(json.dumps(dict(c, release=str(BOX / ('release_%s.json' % tag))), indent=1).encode())
    sys.exit(0)
P = pump.Pump(BOX / 'pump_wait.json')
R, PY = P.c['root']['142'], P.c['python']['142']
LOOK = ("tmux ls 2>/dev/null | grep -c walk02_chain; ls %s/s20261007* %s/authority/s20261007* 2>/dev/null | wc -l; "
        "ls -t %s/service/ex/chain.*.log | head -1 | xargs tail -n 4; echo LOOKED\n" % (R, R, R))
if what == 'wait':
    P.deploy('142')
    P.tmux('142', 'chain', 'phase142.py chain')
    time.sleep(50)
    out = P.until('142', LOOK, 'look', 'LOOKED').splitlines()
    print('\n'.join(out))
    row('chain alive after 50 s', out[0].strip(), '1')
    row('s20261007 permit or records', out[1].strip(), '0')
    row('it says it waits, with the line above the card', any(x.startswith('WAIT CARD s20261007') and 'line=50000' in x for x in out), True)
    row('nothing started', any(x.startswith(('START s20261007', 'CARD READY')) for x in out), False)
elif what == 'hold':
    mig = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
    v = P.ask('142', 'CUDA_VISIBLE_DEVICES=%s %s -I -B %s/service/phase142.py try_hold 2000000000 2>&1 | tail -n 5\n'
              "sleep 1; nvidia-smi --query-gpu=memory.used,memory.free --format=csv,noheader -i 0\n" % (mig, PY, R), 'hold', 90)
    print(json.dumps(v, indent=1))
    row('held after the variable is dropped, MiB taken at least 1907', v['free_before'] - v['free_held'] >= 1907, True)
    row('must fail: after empty_cache nothing is kept', v['reserved_after_empty_cache'], 0)
    row('must fail: the driver sees the block come back', v['free_after_empty_cache'] - v['free_held'] >= 1900, True)
elif what == 'cancel':
    P.until('142', 'touch %s/service/ex/chain.cancel; sleep 25; echo SENT\n' % R, 'cancel', 'SENT')
    out = P.until('142', LOOK, 'look', 'LOOKED').splitlines()
    print('\n'.join(out))
    row('the test chain has ended', out[0].strip(), '0')
    row('s20261007 permit or records', out[1].strip(), '0')
    P.until('142', 'mv -n %s/service/ex/chain.cancel %s/service/ex/chain.cancel.used_1; ls %s/service/ex | grep cancel; echo MOVED\n' % (R, R, R), 'cancel_aside', 'MOVED')
print('RESULT', 'PASS' if not bad else 'FAIL ' + '; '.join(bad))
sys.exit(bool(bad))
