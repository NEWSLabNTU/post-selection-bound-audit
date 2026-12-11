"""Build a deterministic tar of code files and emit a deploy script from a template.

usage: python build_deploy.py TEMPLATE OUT_SCRIPT FILE[=ARCNAME] ...
Replaces __B64__ in the template with the base64 tar and __MANIFEST__ with 'sha256  arcname' lines.
Writes the tar next to OUT_SCRIPT as <OUT_SCRIPT>.tar and prints the tar and file digests.
"""
import base64
import hashlib
import io
import pathlib
import sys
import tarfile


def main():
    tpl, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    items = []
    for a in sys.argv[3:]:
        src, _, arc = a.partition('=')
        items.append((pathlib.Path(src), arc or pathlib.Path(src).name))
    buf = io.BytesIO()
    manifest = []
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as tf:
        for src, arc in sorted(items, key=lambda x: x[1]):
            data = src.read_bytes()
            if b'\r\n' in data:
                raise SystemExit('CRLF in %s' % src)
            ti = tarfile.TarInfo(arc)
            ti.size, ti.mtime, ti.uid, ti.gid, ti.uname, ti.gname = len(data), 1763500000, 0, 0, '', ''
            ti.mode = 0o755 if arc.endswith('.sh') else 0o644
            tf.addfile(ti, io.BytesIO(data))
            manifest.append('%s  %s' % (hashlib.sha256(data).hexdigest(), arc))
    raw = buf.getvalue()
    (out.parent / (out.name + '.tar')).write_bytes(raw)
    text = tpl.read_text(encoding='utf-8').replace('__B64__', base64.b64encode(raw).decode()).replace(
        '__MANIFEST__', '\n'.join(manifest)).replace('__TARSHA__', hashlib.sha256(raw).hexdigest())
    out.write_bytes(text.encode('utf-8'))
    print('tar', hashlib.sha256(raw).hexdigest(), len(raw))
    print('\n'.join(manifest))
    print('script', hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
