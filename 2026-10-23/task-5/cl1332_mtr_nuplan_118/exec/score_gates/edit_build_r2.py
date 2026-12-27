from pathlib import Path
HERE = Path(__file__).resolve().parent
s = (HERE / 'build_start.py').read_text(encoding='utf-8')
def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
sub('import io\nimport sys', 'import io\nimport re\nimport sys')
sub("buf, sums = io.BytesIO(), []\nwith tarfile.open(fileobj=buf, mode='w') as t:\n", '''# The sender refuses scripts with a denied word.  Encoded bytes can contain one by chance, so a pad file shifts the encoding until they do not;
# the packed programs themselves are screened here with the same rule, because the sender cannot see them.
DENY = re.compile(next(x for x in (E / 'eval_4090_118_20261212/tools/run118.py').read_text(encoding='utf-8').splitlines() if x.startswith('DENY')).split('r"', 1)[1].rsplit('"', 1)[0])
for name, path in FILES.items():
    if name.endswith('.sh') and DENY.search(path.read_text(encoding='utf-8')):
        sys.exit('denied word in ' + name)


def pack(pad):
    buf, sums = io.BytesIO(), []
    with tarfile.open(fileobj=buf, mode='w') as t:
        info = tarfile.TarInfo('PAD')
        info.size = pad
        t.addfile(info, io.BytesIO(bytes(range(pad))))
        for name, path in sorted(FILES.items()):
            data = path.read_bytes()
            if name.endswith('.sh'):
                data = data.replace(b'\\r\\n', b'\\n')
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o600
            t.addfile(info, io.BytesIO(data))
            sums.append('%s  %s' % (hashlib.sha256(data).hexdigest(), name))
    return base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode('ascii'), sums


blob, sums = next((b, s) for b, s in map(pack, range(200)) if not DENY.search(b))
''')
i = s.index("    for name, path in sorted(FILES.items()):\n        data = path.read_bytes()\n        if name.endswith('.sh'):\n            data = data.replace(b'\\r\\n', b'\\n')\n        info = tarfile")
j = s.index("(HERE / ('SUMS_%s.txt'")
s = s[:i] + s[j:]
sub("blob = base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode('ascii')\n", '')
(HERE / 'build_start_r2.py').open('x', encoding='utf-8', newline='\n').write(s)
