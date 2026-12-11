# CL1008 side B r2: build the 142 script that ADDS the r2 files to the existing waiter directory
# /tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter (must exist; none of the new names may exist; r1 files untouched).
# New files: s08_waiter_r2.py, rehearse_s08_waiter_r2.py, mutants_s08_waiter_r2.py, arm_s08_waiter_142_r2.sh and
# ARMED_FILES_r2.sha256 (generated here: s08_waiter_r2.py, manifest_real.json and the four bound scripts, the last
# five with the digests they had in the r1 placement #2596).  Same pattern as make_deploy_cl1008.py.
# usage: python -I -B make_deploy_cl1008_r2.py OUT_SCRIPT
import base64, gzip, hashlib, io, os, re, sys, tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
B = '/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter'
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b")
sha = lambda b: hashlib.sha256(b).hexdigest()
KEEP = {  # already on 142 (placement #2596), digests from ARMED_FILES.sha256 r1
    'manifest_real.json': '64add01dbd4caeb1ea8777ab38dccc94789ea1a0c23978cbda1cd65d532e4ace',
    'scripts/DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh': 'c82ef1ec973cc62a03f2907d4088265d340e8e1a77ab51e13178c7c00ed5cfa5',
    'scripts/execute_s08_readcheck_142.sh': 'b5b8dfa0b21eda21d02393f17e2acf43f1f6b9bf7880dbe02acadce6c4a26e64',
    'scripts/launch_s08_formal_142.sh': 'fe639a570b16f61e30105df4fc80583e018f99724b260d7c43ed3ccd410cfc65',
    'scripts/read_s08_formal_status_142.sh': '450b3fc01ccf8d35af36347a40cdd355a3d09de90fcebd2b21896b23568ea1b6',
}
r1 = dict(l.split('  ', 1)[::-1] for l in open(os.path.join(HERE, 'ARMED_FILES.sha256')).read().splitlines())
for n, d in KEEP.items():
    if r1.get(n) != d:
        raise SystemExit('REFUSED: %s in ARMED_FILES.sha256 is %s, expected %s' % (n, r1.get(n), d))
files = {n: open(os.path.join(HERE, n), 'rb').read()
         for n in ('s08_waiter_r2.py', 'rehearse_s08_waiter_r2.py', 'mutants_s08_waiter_r2.py', 'arm_s08_waiter_142_r2.sh')}
armed = dict(KEEP); armed['s08_waiter_r2.py'] = sha(files['s08_waiter_r2.py'])
ab = ''.join('%s  %s\n' % (armed[n], n) for n in sorted(armed)).encode()
files['ARMED_FILES_r2.sha256'] = ab
with open(os.path.join(HERE, 'ARMED_FILES_r2.sha256'), 'xb') as f:
    f.write(ab)

raw = io.BytesIO()
with tarfile.open(fileobj=raw, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in sorted(files):
        ti = tarfile.TarInfo(n); ti.size = len(files[n]); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0; ti.uname = ti.gname = ''
        t.addfile(ti, io.BytesIO(files[n]))
gz = gzip.compress(raw.getvalue(), compresslevel=9, mtime=0)
b64 = base64.b64encode(gz).decode('ascii')
q = lambda s: "'" + s + "'"
names = sorted(files)
L = ['set -eu', 'set -o pipefail', 'export LC_ALL=C', 'B=' + B, "date '+%F %T %z'",
     "AV=$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')", 'echo "AVAILABLE_BYTES $AV"',
     '[ "$AV" -gt 10000000000 ] || { echo "PAUSE: /tmp3 avail $AV"; exit 5; }',
     'test -d $B || { echo "STOP: $B missing"; exit 6; }',
     'test ! -e $B/run_r1 || { echo "STOP: run_r1 exists"; exit 6; }',
     'cd $B', 'sha256sum -c ARMED_FILES.sha256']
L += ['test ! -e %s || { echo "STOP: %s exists"; exit 6; }' % (n, n) for n in names]
L += ["printf '%s\\n' \\"] + ['%s \\' % q(b64[i:i + 76]) for i in range(0, len(b64) - 76, 76)] + \
     ['%s | base64 -d | tar -C $B -xzf - %s' % (q(b64[(len(b64) - 1) // 76 * 76:]), ' '.join(names))]
L += ["printf '%s\\n' \\"] + ['%s \\' % q('%s  %s' % (sha(files[n]), n)) for n in names[:-1]] + \
     ['%s | sha256sum -c -' % q('%s  %s' % (sha(files[names[-1]]), names[-1]))]
L += ['chmod a-w ' + ' '.join(names), 'sha256sum -c ARMED_FILES_r2.sha256', 'ls -la $B',
      "echo DEPLOY_CL1008_R2_OK; date '+%F %T %z'"]
text = '\n'.join(L) + '\n'
assert '<<' not in text
m = DENY.search(text)
if m:
    raise SystemExit('REFUSED: deny pattern %r at %d' % (m.group(0), m.start()))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('DEPLOY %s bytes=%d sha256=%s files=%d gz=%d' % (sys.argv[1], len(text), sha(text.encode()), len(files), len(gz)))
for n in names:
    print('  %s  %s' % (sha(files[n]), n))
