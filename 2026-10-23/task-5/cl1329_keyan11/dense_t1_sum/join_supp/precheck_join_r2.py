"""Read-only 241 precheck before the r2 call of the supplementary joint reading (research 11, 2026-12-22).
r2 of precheck_join.py (#10571): joinx_r2.py bytes; also lists, by name and size only, the r1 folder (opens nothing
there, changes nothing) to confirm where the r1 call stopped.
Renders a request with the same head as receive_join.render (one thread, no CUDA, nice 19, the T1 run's interpreter
with -IB) and the exact joinx.py bytes (pinned), followed by a short tail that runs joinx's own host(), interpreter()
and tree() checks and stats (metadata only, no open) the run root, the restricted folders and the four allowed files.
It opens no restricted file, writes nothing on 241 and prints only counts, a version string and booleans.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/join_supp/precheck_join.py <output request file>
then: python -I -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script <that file> --timeout 120"""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import receive_join_r2 as pc  # noqa: E402

TAIL = b'''

def pre():
    try:
        host()
        version = interpreter()
        root = real(Path(ROOT), 'directory')
        directory(root.lstat())
        for rel in ('restricted',) + tuple('restricted/' + s for s in SEEDS):
            directory(real(root / rel, 'directory').lstat())
        for rel in ALLOWED:
            regular(real(root / rel, 'file').lstat())
        data = tree()
        parent = real(Path(SUPP).parent, 'supp')
        need(parent == real(Path(ROOT).parent, 'supp') and parent.lstat().st_uid == UID, 'supp')
        out = dict(numpy=version, code_files=len(data) - 1,
                   code_bytes=sum(len(b) for k, b in data.items() if k != 'FILES.json'),
                   free_gib=disk_free(parent) // 2 ** 30, supp_absent=not os.path.lexists(SUPP),
                   addendum_absent=not os.path.lexists(os.path.join(ROOT, 'code', ADD)))
        prev = real(Path(PREVIOUS['folder']), 'supp')
        names = sorted(listing(prev, 'supp'))
        out['previous_files'] = len(names)
        out['previous_code'] = sum(1 for n in names if n.startswith('code/'))
        out['previous_other'] = [[n, (prev / n).lstat().st_size] for n in names if not n.startswith('code/')]
    except Hold as e:
        sys.stdout.buffer.write(b'HOLD ' + e.args[0].encode('ascii') + b'\\n')
        return 1
    sys.stdout.buffer.write(b'PRE ' + canon(out) + b'\\n')
    return 0


raise SystemExit(pre())
'''


def main():
    import joinx_r2 as f
    source = (HERE / 'joinx_r2.py').read_bytes()
    assert hashlib.sha256(source).hexdigest() == pc.CODE
    head = (b"set -eu\numask 077\nulimit -c 0\n"
            b"export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1\n"
            b"nice -n 19 " + f.PY.encode('ascii') + b" -IB - <<'PY'\n")
    script = head + source + TAIL + b"PY\n"
    text = script.decode('ascii')
    assert not pc.DENY.search(text) and not pc.RM.search(text)
    out = Path(sys.argv[1])
    with out.open('xb') as w:
        w.write(script)
    print('request %s bytes %d' % (hashlib.sha256(script).hexdigest(), len(script)))


if __name__ == '__main__':
    main()
