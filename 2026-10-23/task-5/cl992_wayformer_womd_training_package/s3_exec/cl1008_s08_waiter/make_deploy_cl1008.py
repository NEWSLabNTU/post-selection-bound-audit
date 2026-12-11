# CL1008 side B: build the 142 placement script for the seed-08 waiter directory
# /tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter (must not exist; WRITE scope womd_v1/launch).  Pattern of
# phase_b make_place_root_record_142.py: tar.gz as base64 lines through builtin printf, no here-document, digest list
# through sha256sum -c, chmod a-w, deny-pattern refusal.  The four bound scripts are taken with the dispatch digests
# asserted; manifest_real.json and ARMED_FILES.sha256 are generated here and written beside this builder too.
# usage: python -I -B make_deploy_cl1008.py OUT_SCRIPT
import base64, gzip, hashlib, io, json, os, re, sys, tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = 'D:/Codex/2026-10-23/task-5/'
B = '/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter'
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b")
sha = lambda b: hashlib.sha256(b).hexdigest()
BOUND = {  # name on 142 -> (PC source, dispatch digest)
    'p1': ('DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh', T5 + 'cl992_wayformer_womd_training_package/DRAFT_READ_P1_WAYFORMER_WOMD06_142.sh',
           'c82ef1ec973cc62a03f2907d4088265d340e8e1a77ab51e13178c7c00ed5cfa5'),
    'readcheck': ('execute_s08_readcheck_142.sh', T5 + 'cl992_wayformer_womd_training_package/s3_exec/seed08_prep_20261211/set/execute_s08_readcheck_142.sh',
                  'b5b8dfa0b21eda21d02393f17e2acf43f1f6b9bf7880dbe02acadce6c4a26e64'),
    'launch': ('launch_s08_formal_142.sh', T5 + 'cl992_wayformer_womd_training_package/s3_exec/seed08_prep_20261211/set/launch_s08_formal_142.sh',
               'fe639a570b16f61e30105df4fc80583e018f99724b260d7c43ed3ccd410cfc65'),
    'status': ('read_s08_formal_status_142.sh', T5 + 'cl992_wayformer_womd_training_package/s3_exec/seed08_prep_20261211/set/read_s08_formal_status_142.sh',
               '450b3fc01ccf8d35af36347a40cdd355a3d09de90fcebd2b21896b23568ea1b6'),
}
OWN = ['s08_waiter.py', 'rehearse_s08_waiter.py', 'mutants_s08_waiter.py', 'prep_d01.py', 'rehearse_detach_142.sh',
       'arm_s08_waiter_142.sh', 'read_s08_waiter_142.sh']

files = {}
man = {}
for k, (name, src, want) in BOUND.items():
    b = open(src, 'rb').read()
    if sha(b) != want:
        raise SystemExit('REFUSED %s: %s != %s' % (src, sha(b), want))
    files['scripts/' + name] = b
    man[k] = {'path': B + '/scripts/' + name, 'sha256': want}
for n in OWN:
    files[n] = open(os.path.join(HERE, n), 'rb').read()
mb = (json.dumps(man, indent=1, sort_keys=True) + '\n').encode()
files['manifest_real.json'] = mb
armed = ['s08_waiter.py', 'manifest_real.json'] + ['scripts/' + v[0] for v in BOUND.values()]
ab = ''.join('%s  %s\n' % (sha(files[n]), n) for n in sorted(armed)).encode()
files['ARMED_FILES.sha256'] = ab
for n, b in (('manifest_real.json', mb), ('ARMED_FILES.sha256', ab)):
    with open(os.path.join(HERE, n), 'xb') as f:
        f.write(b)

raw = io.BytesIO()
with tarfile.open(fileobj=raw, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for n in sorted(files):
        ti = tarfile.TarInfo(n); ti.size = len(files[n]); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0; ti.uname = ti.gname = ''
        t.addfile(ti, io.BytesIO(files[n]))
gz = gzip.compress(raw.getvalue(), compresslevel=9, mtime=0)
b64 = base64.b64encode(gz).decode('ascii')
q = lambda s: "'" + s + "'"
names = ' '.join(sorted(files))
L = ['set -eu', 'set -o pipefail', 'export LC_ALL=C', 'W=/tmp3/thsxw_wf/womd_v1', 'B=' + B, "date '+%F %T %z'",
     "AV=$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')", 'echo "AVAILABLE_BYTES $AV"',
     '[ "$AV" -gt 10000000000 ] || { echo "PAUSE: /tmp3 avail $AV"; exit 5; }',
     'test -d $W/launch || { echo "STOP: $W/launch missing"; exit 6; }',
     'test ! -e $B || { echo "STOP: $B exists"; exit 6; }',
     'mkdir $B $B/scripts $B/rehearsal', 'export TMPDIR=$B/rehearsal']
L += ["printf '%s\\n' \\"] + ['%s \\' % q(b64[i:i + 76]) for i in range(0, len(b64) - 76, 76)] + \
     ['%s | base64 -d | tar -C $B -xzf -' % q(b64[(len(b64) - 1) // 76 * 76:])]
L += ['cd $B', "printf '%s\\n' \\"] + ['%s \\' % q('%s  %s' % (sha(files[n]), n)) for n in sorted(files)[:-1]] + \
     ['%s | sha256sum -c -' % q('%s  %s' % (sha(files[sorted(files)[-1]]), sorted(files)[-1]))]
L += ['chmod a-w ' + names, 'ls -laR $B', "echo DEPLOY_CL1008_OK; date '+%F %T %z'"]
text = '\n'.join(L) + '\n'
assert '<<' not in text
m = DENY.search(text)
if m:
    raise SystemExit('REFUSED: deny pattern %r at %d' % (m.group(0), m.start()))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('DEPLOY %s bytes=%d sha256=%s files=%d gz=%d' % (sys.argv[1], len(text), sha(text.encode()), len(files), len(gz)))
for n in sorted(files):
    print('  %s  %s' % (sha(files[n]), n))
