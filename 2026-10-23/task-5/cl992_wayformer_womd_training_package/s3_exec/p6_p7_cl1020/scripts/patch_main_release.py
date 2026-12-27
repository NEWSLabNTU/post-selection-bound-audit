"""code/cl1038/make_main_release.py from code/handover/make_p7g_release.py: the release holds segment 2 (full action ledger) only, under names with MAIN."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'code/handover/make_p7g_release.py').read_text(encoding='utf-8')
def r(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a)); t = t.replace(a, b)
r('"""The release of the later P7 segments of one seed:', '"""The release of the full action ledger (P7 segment 2) of one seed, without zero gates and positive sets:')
r('make_p7g_release.py OUT_DIR', 'make_main_release.py OUT_DIR')
r('Basis: make_p7f_release.py (seed part, unchanged but for the paths, which SITE holds; SITE_JSON replaces values in the rehearsal).', 'Basis: make_p7g_release.py; changed are the list of segments and the names (patch_main_release.py).')
r('_later', '_main', 3)
r('_LATER', '_MAIN')
r("segments=[first, zero] + sets)", "segments=[first])")
r("full action ledger, zero gates R and V, ten positive sets; allocator", "full action ledger; allocator")
r('waiter for the later P7 segments', 'waiter for the full action ledger')
a, b = t.index("    both = dict(base, ledger"), t.index("    _, code_manifest = manifest()")
t = t[:a] + t[b:]
a, b = t.index("# dispatch order:"), t.index("\n\ndef sha(b)")
t = t[:a] + t[b:]
(D / 'code/cl1038/make_main_release.py').write_bytes(t.encode())
