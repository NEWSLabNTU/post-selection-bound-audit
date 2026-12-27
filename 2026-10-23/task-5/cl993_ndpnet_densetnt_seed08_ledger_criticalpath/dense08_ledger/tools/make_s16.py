"""CL1017-16: build the server-side wait/launch chain files (refuses to overwrite anything).
Usage: <python> -B make_s16.py
Writes:
  scripts_r2/launch08_05.sh            from launch08_04.sh: THRESHOLD_FREE_MIB 4927 (approved, SUPPLEMENT_CL1017_16 section 2)
  outputs/DIFF_S08_R5_20261212.txt     its diff
  server_waiter/gen/*.json             real and rehearsal configs (digests of the bound scripts written in)
  server_waiter/gen/deploy133_s16_01.sh, deploy118_s16_01.sh   base64 deploy with digest checks (no overwrite unless identical)
  server_waiter/gen/setup118_reh_01.sh, setup133_reh_c2_01.sh  rehearsal stand-in inputs
  server_waiter/gen/start_tmux_s16.sh  start one program in a new tmux session (refused if the session or log exists)
  server_waiter/gen/MANIFEST_S16_01.txt  SHA-256 of every file above and of the deployed sources
Expected receipt values come from tools/receipt_check08.py (order digest read from entry_s08/predict_ledger_133.py);
the solo rate from tools/rate1h08.solo_basis() (07 records); the threshold from corun/THRESHOLD_CORUN_INFO02.txt.
"""
import base64, difflib, hashlib, json, re, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / 'tools'))
from receipt_check08 import order_digest  # noqa: E402
import rate1h08  # noqa: E402

SW = D / 'server_waiter'; G = SW / 'gen'
G.mkdir(exist_ok=False)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def new(path, data):
    data = data if isinstance(data, bytes) else data.encode('utf-8')
    with open(path, 'xb') as f:
        f.write(data)
    return sha(data)


# --- launch08_05.sh
src = D / 'scripts_r2/launch08_04.sh'; raw = src.read_bytes()
assert sha(raw) == 'fdc75723a55f0eb6d45328aec4c538385d545fe0d2a9b97e551b5b5aee88ee99'
T = int(re.search(r'^INFO_THRESHOLD_FREE_MIB (\d+) = ', (D / 'corun/THRESHOLD_CORUN_INFO02.txt').read_text(encoding='utf-8'), re.M).group(1))
assert T == 4927, T
old = raw.decode('utf-8'); text = old
for o, n in [
    ("# are recorded in launch.json as corun.own_or_unknown. The card condition is free GPU memory >= THRESHOLD_FREE_MIB. make_s08_r4.py.\n",
     "# are recorded in launch.json as corun.own_or_unknown. The card condition is free GPU memory >= THRESHOLD_FREE_MIB. make_s08_r4.py.\n"
     "# r5 (CL1017-16), supersedes launch08_04.sh: THRESHOLD_FREE_MIB 4927 (approved in SUPPLEMENT_CL1017_16); run on 133 by\n"
     "# server_waiter/chain133_08.py from a digest-checked copy. make_s16.py.\n"),
    ("THRESHOLD_FREE_MIB = 3732  # dense08_ledger/corun/THRESHOLD_CORUN_01.txt (CL1017-11)\n",
     "THRESHOLD_FREE_MIB = %d  # dense08_ledger/corun/THRESHOLD_CORUN_INFO02.txt (derived CL1017-12, approved CL1017-16)\n" % T)]:
    assert text.count(o) == 1, o[:60]
    text = text.replace(o, n)
L5 = D / 'scripts_r2/launch08_05.sh'
new(L5, text)
new(D / 'outputs/DIFF_S08_R5_20261212.txt', ''.join(difflib.unified_diff(
    old.splitlines(keepends=True), text.splitlines(keepends=True), fromfile='scripts_r2/launch08_04.sh', tofile='scripts_r2/launch08_05.sh', n=0)))

# --- paths
BASE118 = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0'
B118 = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212'
NASB = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'
NAS_REAL, NAS_REH = NASB + '/dense08_handoff_20261212', NASB + '/dense08_handoff_rehearsal_20261212'
N = '/var/tmp/thsxw_dense08_root_20261211'; S = N + '/server_waiter'; RR = N + '/dryrun/chain_rehearsal_01'
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
CAP = '2026-12-14T12:00:00+08:00'
EXPECTED = dict(exit_code=0, epoch=30, adam_max_step=727320,
                run=dict(seed=20261008, order_sha256=order_digest(20261008), members=387903, batch_size=16, updates_per_epoch=24244))
solo, _ = rate1h08.solo_basis()

# --- files deployed to 133 (S) and 118 (B118)
srcs133 = {'chain133_08.py': SW / 'chain133_08.py', 'launch08_05.sh': L5, 'read08_root.sh': D / 'scripts_r2/read08_root.sh',
           'poll133_08_r2.sh': D / 'scripts_r2/poll133_08_r2.sh', 'write_rate1h08.sh': D / 'scripts_r2/write_rate1h08.sh',
           'standin_launch08.sh': SW / 'standin_launch08.sh', 'standin_read08.sh': SW / 'standin_read08.sh'}
pinned = {'read08_root.sh': 'b83de735', 'poll133_08_r2.sh': '41662893', 'write_rate1h08.sh': 'ada81ca0'}
for k, p in pinned.items():
    assert sha(srcs133[k].read_bytes()).startswith(p), k
dig = {k: sha(p.read_bytes()) for k, p in srcs133.items()}


def bound(name):
    return dict(path=S + '/' + name, sha256=dig[name])


def chain_cfg(tag, **kw):
    c = dict(name=tag, expected=EXPECTED, entry_path=W + '/entry_s08/predict_ledger_133.py', weight_name='last.pt',
             receipt_name='formal_20261008.complete.json', gpu_uuid='GPU-d009f623-6933-aef3-659f-46d609b322b8',
             threshold_free_mib=T, free_mib_override=None, bad_retries=3, solo_rows_per_s=solo,
             poll=bound('poll133_08_r2.sh'), write=bound('write_rate1h08.sh'))
    c.update(kw)
    return c


real133 = chain_cfg('real', log=S + '/chain133_real.log', handoff_dir=NAS_REAL, checkpoint_dir=N + '/checkpoints/densetnt/20261008',
                    lock_dir=N + '/launch08.lock', runtime_dir=N + '/runtime/full_densetnt_20261008', interval_s=300, cap=CAP,
                    launch=bound('launch08_05.sh'), launch_args=[], read=bound('read08_root.sh'), read_args=['solo', '600'],
                    rate_wait_s=3600, rate_target_dir=N)


def reh133(tag, handoff, root, **kw):
    return chain_cfg('rehearsal ' + tag, log=RR + '/%s.log' % tag, handoff_dir=handoff, checkpoint_dir=root + '/checkpoints',
                     lock_dir=root + '/launch08.lock', runtime_dir=root + '/runtime_standin', interval_s=3, cap_after_s=600,
                     launch=bound('standin_launch08.sh'), launch_args=[root + '/runtime_standin', root + '/LAUNCH_COUNT.txt'],
                     read=bound('standin_read08.sh'), read_args=[root + '/read_state.txt'], rate_wait_s=5,
                     rate_target_dir=N + '/dryrun/rate1h_rehearsal_' + tag, **kw)


cfg133 = {'chain133_real.json': real133,
          'chain133_reh_C1.json': reh133('C1', NAS_REH + '/H1', RR + '/C1'),
          'chain133_reh_C2.json': reh133('C2', RR + '/C2/handoff', RR + '/C2'),
          'chain133_reh_C3.json': reh133('C3', NAS_REH + '/H1', RR + '/C1'),
          'chain133_reh_C4.json': dict(reh133('C4', NAS_REH + '/H1', RR + '/C4', free_mib_override=T - 1), cap_after_s=20)}


def h118(tag, src_dir, out, log, **kw):
    c = dict(name=tag, log=log, source_weight=src_dir + '/last.pt', source_receipt=src_dir + '/formal_20261008.complete.json',
             handoff_dir=out, expected=EXPECTED, bad_retries=3)
    c.update(kw)
    return c


cfg118 = {'handoff118_real.json': h118('real', BASE118, NAS_REAL, B118 + '/handoff118_real.log', train_pids=[704273, 704281],
                                       interval_s=300, cap=CAP)}
cfg118['handoff118_real.json']['source_weight'] = BASE118 + '/formal_20261008/last.pt'
cfg118['handoff118_reh_H1.json'] = h118('rehearsal H1', B118 + '/reh/R1', NAS_REH + '/H1', B118 + '/reh/H1.log', train_pids=[],
                                         interval_s=3, cap_after_s=300)
cfg118['handoff118_reh_H2.json'] = h118('rehearsal H2', B118 + '/reh/R2', NAS_REH + '/H2', B118 + '/reh/H2.log', train_pids=[],
                                         interval_s=3, cap_after_s=300)
man = []
cfgbytes = {}
for name, c in list(cfg133.items()) + list(cfg118.items()):
    b = (json.dumps(c, indent=2) + '\n').encode('utf-8')
    cfgbytes[name] = b
    man.append((new(G / name, b), 'gen/' + name))


def deploy_script(host, dest, files):
    lines = ['nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader',
             '# CL1017-16 deploy on %s into %s (made by make_s16.py). An existing file is accepted only if byte-identical.' % (host, dest),
             '# Starts nothing; writes nothing outside %s.' % dest, 'set -eu', 'D=%s' % dest, 'echo "START $(date -Is)"',
             'df -B1 --output=target,avail "$(dirname "$D")" | tail -1', 'mkdir -p "$D"', 'T=$(mktemp -d "$D/.deploy.XXXXXX")']
    for name, data in files:
        lines += ["base64 -d > \"$T/%s\" <<'B64'" % name, base64.encodebytes(data).decode().rstrip('\n'), 'B64',
                  'echo "%s  $T/%s" | sha256sum -c --quiet' % (sha(data), name),
                  'if test -e "$D/%s"; then cmp "$T/%s" "$D/%s" && echo "PRESENT_IDENTICAL %s"; else mv -n "$T/%s" "$D/%s" && echo "PLACED %s"; fi'
                  % (name, name, name, name, name, name, name)]
    lines += ['rm -rf "$T"', 'cd "$D" && sha256sum ' + ' '.join(n for n, _ in files), 'echo "END $(date -Is)"']
    return '\n'.join(lines) + '\n'


files133 = [(k, p.read_bytes()) for k, p in srcs133.items()] + [(k, cfgbytes[k]) for k in cfg133]
files118 = [('handoff118_08.py', (SW / 'handoff118_08.py').read_bytes())] + [(k, cfgbytes[k]) for k in cfg118]
man.append((new(G / 'deploy133_s16_01.sh', deploy_script('133', S, files133)), 'gen/deploy133_s16_01.sh'))
man.append((new(G / 'deploy118_s16_01.sh', deploy_script('118', B118, files118)), 'gen/deploy118_s16_01.sh'))

setup118 = '''nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-16 rehearsal inputs on 118 (made by make_s16.py): stand-in weight (64 KiB random) and receipts in %(B)s/reh/R1 (valid)
# and R2 (checkpoint_sha256 with its first hex character changed); creates the NAS rehearsal parent %(NR)s. Reads no real file.
set -eu
python3 -B - <<'PY'
import hashlib, json, os
from pathlib import Path
cfg = json.loads(Path('%(B)s/handoff118_reh_H1.json').read_text())
reh = Path('%(B)s/reh'); reh.mkdir(exist_ok=False)
w = os.urandom(65536); d = hashlib.sha256(w).hexdigest()
for tag, digest in (('R1', d), ('R2', ('0' if d[0] != '0' else '1') + d[1:])):
    p = reh / tag; p.mkdir()
    (p / 'last.pt').write_bytes(w)
    rec = dict(exit_code=0, epoch=30, adam_max_step=727320, run=cfg['expected']['run'], checkpoint_sha256=digest, bytes=len(w), standin=True)
    (p / 'formal_20261008.complete.json').write_text(json.dumps(rec))
    print(tag, 'weight', d, 'receipt checkpoint_sha256', digest)
Path('%(NR)s').mkdir(exist_ok=False)
print('NAS rehearsal parent created', '%(NR)s')
PY
''' % dict(B=B118, NR=NAS_REH)
man.append((new(G / 'setup118_reh_01.sh', setup118), 'gen/setup118_reh_01.sh'))

setup133 = '''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
# CL1017-16 rehearsal C2 input on 133 (made by make_s16.py): copy the H1 handoff from the NAS into %(RR)s/C2/handoff and
# change the first hex character of the receipt's checkpoint_sha256; handoff.json is rewritten to match the changed receipt
# bytes, so the only fault is receipt digest != weight digest. Writes only under %(RR)s/C2.
set -eu
python3 -B - <<'PY'
import hashlib, json
from pathlib import Path
src = Path('%(NR)s/H1'); out = Path('%(RR)s/C2/handoff'); out.mkdir(parents=True, exist_ok=False)
man = json.loads((src / 'handoff.json').read_bytes())
w = (src / man['weight_name']).read_bytes(); rec = json.loads((src / man['receipt_name']).read_bytes())
d = rec['checkpoint_sha256']; rec['checkpoint_sha256'] = ('0' if d[0] != '0' else '1') + d[1:]
rb = json.dumps(rec).encode()
(out / man['weight_name']).write_bytes(w); (out / man['receipt_name']).write_bytes(rb)
man.update(receipt_bytes=len(rb), receipt_sha256=hashlib.sha256(rb).hexdigest(), note='rehearsal C2: receipt digest changed by one character')
(out / 'handoff.json').write_text(json.dumps(man, indent=2))
print('C2 handoff', out, 'weight', hashlib.sha256(w).hexdigest(), 'receipt checkpoint_sha256', rec['checkpoint_sha256'])
PY
''' % dict(RR=RR, NR=NAS_REH)
man.append((new(G / 'setup133_reh_c2_01.sh', setup133), 'gen/setup133_reh_c2_01.sh'))

start = '''# CL1017-16: start one program in a new detached tmux session (made by make_s16.py).
# Usage: bash -s -- <session> <program dir> <program> <config> <log>
# Refused if the session exists or the log exists. The program runs as: python3 -B <dir>/<program> <dir>/<config>.
# Prints tmux ls and the log head after 4 s. Sends no signal.
set -eu
s=$1; d=$2; prog=$3; cfg=$4; log=$5
echo "NOW $(date -Is)"
if tmux has-session -t "$s" 2>/dev/null; then echo "REFUSED: tmux session $s exists"; exit 1; fi
if test -e "$log"; then echo "REFUSED: log $log exists"; exit 1; fi
tmux new-session -d -s "$s" "python3 -B $d/$prog $d/$cfg"
sleep 4
tmux ls 2>&1 | grep -F "$s" || echo "SESSION $s not listed (ended already?)"
echo "--- log head"; head -5 "$log" 2>&1 | cut -c1-400
'''
man.append((new(G / 'start_tmux_s16.sh', start), 'gen/start_tmux_s16.sh'))
for k, p in srcs133.items():
    man.append((dig[k], str(p.relative_to(D)).replace('\\', '/')))
man.append((sha((SW / 'handoff118_08.py').read_bytes()), 'server_waiter/handoff118_08.py'))
man.append((sha((D / 'outputs/DIFF_S08_R5_20261212.txt').read_bytes()), 'outputs/DIFF_S08_R5_20261212.txt'))
body = ''.join('%s  %s\n' % x for x in man) + 'threshold_free_mib %d solo_rows_per_s %r order_sha256 %s\n' % (T, solo, EXPECTED['run']['order_sha256'])
new(G / 'MANIFEST_S16_01.txt', body)
print(body, end='')
