# CL992-S3 phase B: build the 142 script that places the four owner-checked files (owner message 2026-12-08,
# records\OWNER_MESSAGE_2026-12-08_PLACE_142.txt) under /tmp3/thsxw_wf/womd_v1/receipts/root_record.
# Pattern of make_deploy_142_r4a.py (which stays as delivered): no here-document; the tar (gzip) travels as base64 lines
# that bash's builtin printf writes into a pipe to base64 -d | tar; the digest list travels the same way into
# sha256sum -c -.  Writes only under womd_v1 (receipts/root_record and logs/place_tmp); deletes nothing.
# The builder hashes every PC file against its expected digest, refuses a script containing '<<', and refuses a
# script the ssh142.py deny pattern would match (base64 text can form a denied word).
# On 142: df/free; avail above LINE or exit 5; womd_v1/receipts must exist (exit 6); none of the four names may exist
# in receipts/root_record (exit 6); extract; sha256sum -c; chmod a-w; print digests; PLACE_OK.
# usage: python -I -B make_place_root_record_142.py OUT_SCRIPT
import base64, gzip, hashlib, io, re, sys, tarfile

W = '/tmp3/thsxw_wf/womd_v1'
MOUNT = '/tmp3'
LINE = 10000000000  # 10 GB; the payload is under 4 MB
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b")
RR = 'D:/Codex/2026-10-23/task-5/cl992_wayformer_womd_training_package/s3_exec/phase_b/root_record/'
ITEMS = [
    ('ACCEPTANCE_BASIS_v2.txt', 'a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1'),
    ('PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK_r2.md', 'd20b954031c9bcb6eafb4efe9adaa25f9d679f5a1200346b9a1949cb33581d6e'),
    ('ROOT_RECORD_WOMD_LZF_v2.json', '7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350'),
    ('SEGMENT_INDICES_v1.json', '8f2515b8edfdeb4d0521c03880866adda047a318b2de7cbec6dc7ac088057013'),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def q(s):
    assert "'" not in s and '\n' not in s, s
    return "'" + s + "'"


def piped(words, consumer):
    return ["printf '%s\\n' \\"] + ['%s \\' % q(w) for w in words[:-1]] + ['%s | %s' % (q(words[-1]), consumer)]


def main(out):
    raw = io.BytesIO()
    rows = []
    with tarfile.open(fileobj=raw, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for name, want in sorted(ITEMS):
            data = open(RR + name, 'rb').read()
            got = sha(data)
            if got != want:
                raise SystemExit('REFUSED %s: PC file has %s, expected %s' % (name, got, want))
            ti = tarfile.TarInfo(name); ti.size = len(data); ti.mtime = 0; ti.mode = 0o644; ti.uid = ti.gid = 0
            ti.uname = ti.gname = ''
            t.addfile(ti, io.BytesIO(data))
            rows.append((got, name))
    gz = gzip.compress(raw.getvalue(), compresslevel=9, mtime=0)
    b64 = base64.b64encode(gz).decode('ascii')
    names = ' '.join(n for _, n in rows)
    lines = ['set -eu', 'set -o pipefail', 'export LC_ALL=C', 'W=%s' % W, 'D=$W/receipts/root_record', "date '+%F %T %z'",
             'df -B1 %s' % MOUNT, 'free -b',
             "AV=$(df -B1 --output=avail %s | tail -1 | tr -d ' ')" % MOUNT,
             '[ "$AV" -gt %d ] || { echo "PAUSE: %s avail $AV not above the line"; exit 5; }' % (LINE, MOUNT),
             'test -d $W/receipts -a -d $W/logs || { echo "STOP: $W/receipts or $W/logs missing"; exit 6; }',
             'for n in %s; do test ! -e "$D/$n" || { echo "STOP: root_record/$n exists"; exit 6; }; done' % names,
             'mkdir -p $D $W/logs/place_tmp', 'export TMPDIR=$W/logs/place_tmp']
    lines += piped([b64[i:i + 76] for i in range(0, len(b64), 76)], 'base64 -d | tar -C $D -xzf -')
    lines += ['cd $D'] + piped(['%s  %s' % r for r in rows], 'sha256sum -c -')
    lines += ['chmod a-w %s' % names, 'sha256sum %s' % names, 'ls -la $D', "echo PLACE_OK; date '+%F %T %z'"]
    text = '\n'.join(lines) + '\n'
    if '<<' in text:
        raise SystemExit('REFUSED: here-document marker')
    m = DENY.search(text)
    if m:
        raise SystemExit('REFUSED: deny pattern matches %r at offset %d' % (m.group(0), m.start()))
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('PLACE_SCRIPT %s files=%d tar_bytes=%d gz_bytes=%d lines=%d bytes=%d sha256=%s' % (
        out, len(rows), len(raw.getvalue()), len(gz), len(lines), len(text.encode()), sha(text.encode())))
    for r in rows:
        print('  %s  %s' % r)


if __name__ == '__main__':
    main(sys.argv[1])
