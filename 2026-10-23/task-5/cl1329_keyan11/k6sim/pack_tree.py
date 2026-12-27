"""Research 11, CL1329. Pack the DenseTNT K6 code tree for the synthetic timing on 118.
Code only: the a02 numeric tree with the CL1327 overlay (variant A), optionally with the
CL1328 NumPy distance file swapped in (variant B). No data, no study file.
Usage: python -B pack_tree.py <T5 root> <A|B> <output tar.gz> <output manifest tsv>
"""
import hashlib, io, json, sys, tarfile
from pathlib import Path


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    t5 = Path(sys.argv[1])
    variant, out, listing = sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
    assert variant in ('A', 'B')
    base = t5 / 'cl1324_keyan10/dense/numeric_a02_r2'
    over = t5 / 'cl1327_keyan10/dense'
    pins = json.loads((over / 'OVERLAY_r2.json').read_bytes())
    assert sha((over / 'OVERLAY_r2.json').read_bytes()) == '9fb63d33e1e296e942de7127ce5db8cb00f323fef2ec92cfda2363512ab93a09'
    files = {}
    origin = {}
    for p in sorted(base.rglob('*')):
        if p.is_file():
            name = p.relative_to(base).as_posix()
            files[name] = p.read_bytes()
            origin[name] = 'a02_r2'
    for name, digest in pins.items():
        q = over / name
        if q.is_file():
            files[name] = q.read_bytes()
            origin[name] = 'cl1327'
        assert name in files, name
        assert sha(files[name]) == digest, name
    unpinned = sorted(set(files) - set(pins))
    if variant == 'B':
        name = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py'
        new = (t5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1328_dense/cl240_core.py').read_bytes()
        assert sha(new) == 'a25b29d79bafd739f14fecf23974c504f384eea3694ab2894ba1aea423583645'
        assert name in files and files[name] != new
        files[name] = new
        origin[name] = 'cl1328_numpy'
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=6, format=tarfile.PAX_FORMAT) as tar:
        for name in sorted(files):
            info = tarfile.TarInfo('tree' + variant + '/' + name)
            info.size = len(files[name])
            info.mode = 0o600
            info.mtime = 0
            tar.addfile(info, io.BytesIO(files[name]))
    with out.open('xb') as f:
        f.write(buf.getvalue())
    with listing.open('x', encoding='utf-8', newline='\n') as f:
        for name in sorted(files):
            f.write('%s  %s\t%s\n' % (sha(files[name]), name, origin[name]))
    print('variant', variant, 'files', len(files), 'pinned', len(pins), 'unpinned', len(unpinned),
          'overlay', sum(v == 'cl1327' for v in origin.values()))
    print('unpinned', unpinned)
    print('tar', out.name, len(buf.getvalue()), sha(buf.getvalue()))
    print('manifest', listing.name, sha(listing.read_bytes()))


if __name__ == '__main__':
    main()
