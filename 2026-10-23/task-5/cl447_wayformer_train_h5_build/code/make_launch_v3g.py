"""CL447 supplement 12 decision 2: emit the conditional v3g launch script with a launch-time check of the three
data-determining code files against code/versions/SHA256SUMS.txt (read from that file now, never typed).
argv: <out script>"""
import json
import sys

NAMES = ('run_full_wayformer_h5.py', 'verify_full_h5_wf.py', 'wf_native.py')
want = {}
for line in open('code/versions/SHA256SUMS.txt', encoding='utf-8'):
    digest, name = line.split(None, 1)
    name = name.strip().lstrip('*')
    if name.startswith('./'):
        name = name[2:]
    for n in NAMES:
        if name == 'code/' + n:
            if n in want:
                raise SystemExit('duplicate entry: ' + n)
            want[n] = digest
if set(want) != set(NAMES):
    raise SystemExit('version table lacks one of the three files')
cfg = json.load(open('deploy/wf_config_v5g.json'))['wf_code']
S = '/mnt/disk1/thsxw/cl447_wayformer_h5'
for n in NAMES:
    if cfg[n]['sha256'] != want[n] or cfg[n]['path'] != '%s/code/%s' % (S, n):
        raise SystemExit('config v5g differs from the version table: ' + n)
base = open('remote/s_d14_v3g.sh', encoding='utf-8').read().replace('deploy 14', 'deploy 15 (three-file SHA check)')
marker = 'test -e $S/code/wf_driver_v3g.py && { echo "v3g exists"; exit 7; }'
if base.count(marker) != 1:
    raise SystemExit('marker not found')
check = ("echo \"CODE3 check against code/versions/SHA256SUMS.txt\"\n"
         "(cd $S && sha256sum -c - <<'CODE3EOF'\n"
         + ''.join('%s  code/%s\n' % (want[n], n) for n in NAMES) +
         "CODE3EOF\n"
         ") || { echo \"CODE3_MISMATCH_STOP\"; exit 0; }\n"
         "echo \"CODE3_OK\"\n")
open(sys.argv[1], 'w', encoding='utf-8', newline='\n').write(base.replace(marker, check + marker))
