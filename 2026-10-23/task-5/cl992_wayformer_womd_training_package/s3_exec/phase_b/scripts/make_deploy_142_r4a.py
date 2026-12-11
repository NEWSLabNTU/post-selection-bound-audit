# CL992-S3 phase B: build the 142 code deploy script from a manifest, after the pattern of the base64-tar launches.
# r4a (copy of make_deploy_142.py a150add1... (deploy 1's builder), which stays as delivered; the executor's O2 choice of
# 2026-12-06 22:23, accepted in review 033e4d7f section 5): the generated script carries no here-document.  The tar
# travels as base64 lines that bash's builtin printf writes into a pipe to base64 -d | tar, and the digest list
# travels the same way into sha256sum -c -; bash creates no temporary file for either.  Before its first write the
# script exports TMPDIR under $W/logs (O2).  The builder refuses to write a script that contains '<<'.
# Manifest (JSON): {"items": [{"name": "<path under womd_v1/code>", "src": "<PC path>", "sha256": "<expected>"}, ...],
#                   "first": true|false}
# Every PC file is hashed and must equal its expected digest (acceptance S4: each code file checked on both ends);
# the tar is deterministic (sorted names, mtime 0, uid/gid 0, mode 0644); the generated script, on 142:
#   df -B1 /tmp3 and free -b; avail above the accepted line or exit 5; first deploy: womd_v1 must not exist (exit 6);
#   later deploys: no name in the tar may already exist under code/ (exit 6); extract into code/; sha256sum -c of every
#   file; chmod a-w on the files deployed.  Prints DEPLOY_OK and the digests.
# Stand-in (PC rehearsal of the script's form only): --standin-w, --standin-mount and --standin-line replace W, the
# /tmp3 mount and the line; nothing else in the text changes.
# usage: python -I -B make_deploy_142_r4a.py MANIFEST OUT_SCRIPT [--standin-w DIR --standin-mount DIR --standin-line N]
import argparse, base64, hashlib, io, json, sys, tarfile

LINE = 510000000000
W = '/tmp3/thsxw_wf/womd_v1'
MOUNT = '/tmp3'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def q(s):
    """A single-quoted shell word; the payload lines (base64, hex digests, code paths) hold no quote."""
    assert "'" not in s and '\n' not in s, s
    return "'" + s + "'"


def piped(words, consumer):
    """printf '%s\\n' w1 w2 ... | consumer, one word per line with backslash continuation (builtin printf: no exec)."""
    return ["printf '%s\\n' \\"] + ['%s \\' % q(w) for w in words[:-1]] + ['%s | %s' % (q(words[-1]), consumer)]


def main(a):
    m = json.load(open(a.manifest, encoding='utf-8'))
    w, mount, line = a.standin_w or W, a.standin_mount or MOUNT, a.standin_line if a.standin_line is not None else LINE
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
    lines = ['nvidia-smi -L', 'set -eu', 'set -o pipefail', 'export LC_ALL=C', 'W=%s' % w, "date '+%F %T %z'", 'df -B1 %s' % mount, 'free -b',
             "AV=$(df -B1 --output=avail %s | tail -1 | tr -d ' ')" % mount,
             '[ "$AV" -gt %d ] || { echo "PAUSE: %s avail $AV not above the line"; exit 5; }' % (line, mount)]
    if m.get('first'):
        lines += ['test ! -e $W || { echo "STOP: $W exists before the first deploy"; exit 6; }',
                  'mkdir -p $W/code $W/control $W/receipts/P4 $W/logs']
    else:
        lines += ['test -d $W/code -a -d $W/logs || { echo "STOP: $W/code or $W/logs missing"; exit 6; }',
                  'for n in %s; do test ! -e "$W/code/$n" || { echo "STOP: code/$n exists"; exit 6; }; done' % names]
    lines += ['mkdir -p $W/logs/deploy_tmp', 'export TMPDIR=$W/logs/deploy_tmp']
    lines += piped([b64[i:i + 76] for i in range(0, len(b64), 76)], 'base64 -d | tar -C $W/code -xf -')
    lines += ['cd $W/code'] + piped(['%s  %s' % r for r in rows], 'sha256sum -c -')
    lines += ['chmod a-w %s' % names, 'sha256sum %s' % names, 'ls -la $W/code', "echo DEPLOY_OK; date '+%F %T %z'"]
    text = '\n'.join(lines) + '\n'
    if '<<' in text:
        raise SystemExit('REFUSED: the generated script contains a here-document marker')
    with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('DEPLOY_SCRIPT %s files=%d tar_bytes=%d lines=%d sha256=%s standin=%s' % (
        a.out, len(rows), len(buf.getvalue()), len(lines), sha(open(a.out, 'rb').read()), bool(a.standin_w)))
    for r in rows:
        print('  %s  %s' % r)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('manifest'); ap.add_argument('out')
    ap.add_argument('--standin-w'); ap.add_argument('--standin-mount'); ap.add_argument('--standin-line', type=int)
    main(ap.parse_args())
