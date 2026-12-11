# CL992-S3 phase B step 2: build the 241 launch script from a manifest, after make_deploy_142.py (unchanged) and the
# base64-tar launches.  Manifest (JSON): {"items": [{"name": "<file name under cl992_s3/code>", "src": "<PC path>",
# "sha256": "<expected>"}, ...]}.
# Every PC file is hashed and must equal its expected digest (acceptance S4); every file is scanned with ssh_log.py's
# own DENY and rm patterns, because the wrapper does not decode the base64 payload; the tar is deterministic (sorted
# names, mtime 0, uid/gid 0, mode 0644).  The generated script, on 241:
#   nvidia-smi -L; df -B1 /mnt/evo and free -b; avail at least peak + line (11e9) or exit 5; cl992_s3 must not exist
#   (exit 6); mkdir; extract into cl992_s3/code; sha256sum -c of every file; chmod a-w on the files;
#   starts s3_step2_241.sh detached (nohup setsid, stdin /dev/null) and prints its pid and first log lines.
# usage: python -I -B make_step2_launch_241.py MANIFEST OUT_SCRIPT
import base64, hashlib, io, json, re, sys, tarfile

S3 = '/mnt/evo/thsxw/womd_train/cl992_s3'
NEED = 11000000000
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b")
RM = re.compile(r"\brm\s+[^;&|\n]*")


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
            if '/' in it['name'] or it['name'].startswith('.'):
                raise SystemExit('REFUSED %s: a plain file name is expected' % it['name'])
            text = data.decode('utf-8', 'replace')
            hits = [x.group(0) for x in DENY.finditer(text)] + [x.group(0) for x in RM.finditer(text)]
            if hits:
                raise SystemExit('REFUSED %s: ssh_log patterns in the payload: %r' % (it['name'], hits[:5]))
            ti = tarfile.TarInfo(it['name']); ti.size = len(data); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0
            ti.uname = ti.gname = ''
            t.addfile(ti, io.BytesIO(data))
            rows.append((got, it['name']))
    b64 = base64.b64encode(buf.getvalue()).decode('ascii')
    names = ' '.join(n for _, n in rows)
    lines = ['nvidia-smi -L', 'set -eu', 'export LC_ALL=C', 'S3=%s' % S3, "date '+%F %T %z'", 'hostname',
             'df -B1 /mnt/evo', 'free -b',
             "AV=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ')",
             '[ "$AV" -ge %d ] || { echo "PAUSE: /mnt/evo avail $AV below peak + line"; exit 5; }' % NEED,
             'test ! -e $S3 || { echo "STOP: $S3 exists"; exit 6; }',
             'mkdir -p $S3/code $S3/logs',
             "base64 -d <<'B64EOF' | tar -C $S3/code -xf -"] + [b64[i:i + 76] for i in range(0, len(b64), 76)] + [
             'B64EOF', 'cd $S3/code', "sha256sum -c <<'SHAEOF'"] + ['%s  %s' % r for r in rows] + [
             'SHAEOF', 'chmod a-w %s' % names, 'sha256sum %s' % names,
             'nohup setsid bash $S3/code/s3_step2_241.sh > $S3/logs/runner.out 2>&1 < /dev/null &',
             'echo "RUNNER_PID $!"', 'sleep 3', 'ps -o pid,etimes,args -p $! || true',
             'cat $S3/logs/runner.log || true', "echo LAUNCH_OK; date '+%F %T %z'"]
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('LAUNCH_SCRIPT %s files=%d tar_bytes=%d sha256=%s' % (out, len(rows), len(buf.getvalue()), sha(open(out, 'rb').read())))
    for r in rows:
        print('  %s  %s' % r)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
