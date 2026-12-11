# CL992-S3 phase B: build the 142 code deploy script from a manifest, after the pattern of the base64-tar launches.
# Manifest (JSON): {"items": [{"name": "<path under womd_v1/code>", "src": "<PC path>", "sha256": "<expected>"}, ...],
#                   "first": true|false}
# Every PC file is hashed and must equal its expected digest (acceptance S4: each code file checked on both ends);
# the tar is deterministic (sorted names, mtime 0, uid/gid 0, mode 0644); the generated script, on 142:
#   df -B1 /tmp3 and free -b; avail above the accepted line or exit 5; first deploy: womd_v1 must not exist (exit 6);
#   later deploys: no name in the tar may already exist under code/ (exit 6); extract into code/; sha256sum -c of every
#   file; chmod a-w on the files deployed.  Prints DEPLOY_OK and the digests.
# usage: python -I -B make_deploy_142.py MANIFEST OUT_SCRIPT
import base64, hashlib, io, json, sys, tarfile

LINE = 510000000000
W = '/tmp3/thsxw_wf/womd_v1'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(manifest, out):
    m = json.load(open(manifest, encoding='utf-8'))
    buf = io.BytesIO()
    rows = []
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for it in sorted(m['items'], key=lambda x: x['name']):
            data = open(it['src'], 'rb').read()
            got = sha(data)
            if got != it['sha256']:
                raise SystemExit('REFUSED %s: PC file %s has %s, expected %s' % (it['name'], it['src'], got, it['sha256']))
            assert not it['name'].startswith('/') and '..' not in it['name'].split('/')
            ti = tarfile.TarInfo(it['name']); ti.size = len(data); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0
            ti.uname = ti.gname = ''
            t.addfile(ti, io.BytesIO(data))
            rows.append((got, it['name']))
    b64 = base64.b64encode(buf.getvalue()).decode('ascii')
    names = ' '.join(n for _, n in rows)
    lines = ['nvidia-smi -L', 'set -eu', 'export LC_ALL=C', 'W=%s' % W, "date '+%F %T %z'", 'df -B1 /tmp3', 'free -b',
             "AV=$(df -B1 --output=avail /tmp3 | tail -1 | tr -d ' ')",
             '[ "$AV" -gt %d ] || { echo "PAUSE: /tmp3 avail $AV not above the line"; exit 5; }' % LINE]
    if m.get('first'):
        lines += ['test ! -e $W || { echo "STOP: $W exists before the first deploy"; exit 6; }',
                  'mkdir -p $W/code $W/control $W/receipts/P4 $W/logs']
    else:
        lines += ['for n in %s; do test ! -e "$W/code/$n" || { echo "STOP: code/$n exists"; exit 6; }; done' % names]
    lines += ["base64 -d <<'B64EOF' | tar -C $W/code -xf -"] + [b64[i:i + 76] for i in range(0, len(b64), 76)] + ['B64EOF',
              'cd $W/code', "sha256sum -c <<'SHAEOF'"] + ['%s  %s' % r for r in rows] + ['SHAEOF',
              'chmod a-w %s' % names, 'sha256sum %s' % names, 'ls -la $W/code', "echo DEPLOY_OK; date '+%F %T %z'"]
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('DEPLOY_SCRIPT %s files=%d tar_bytes=%d sha256=%s' % (out, len(rows), len(buf.getvalue()), sha(open(out, 'rb').read())))
    for r in rows:
        print('  %s  %s' % r)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
