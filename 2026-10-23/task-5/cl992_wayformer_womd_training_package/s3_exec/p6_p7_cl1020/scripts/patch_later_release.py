"""make_p7g_release.py (released, bd671a83) -> code/cl1058/make_later_release.py: the same release without the action-ledger segment.  Every old text must occur exactly `n` times."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]
raw = (H / 'code/handover/make_p7g_release.py').read_bytes()
assert hashlib.sha256(raw).hexdigest().startswith('bd671a83')
t = raw.decode()
for n, old, new in [
    (1, '"""The release of the later P7 segments of one seed: waiter config,', '"""The release of zero gates and positive sets of one seed, from its sealed full action ledger: waiter config,'),
    (1, 'make_p7g_release.py OUT_DIR SS P6_MANIFEST REF_SEAL GATES_SEAL MIN_FREE_MIB FIT_EXIT [SITE_JSON]\n', 'make_later_release.py OUT_DIR SS P6_MANIFEST REF_SEAL GATES_SEAL LEDGER_SEAL MIN_FREE_MIB FIT_EXIT [SITE_JSON]\n'),
    (1, 'Basis: make_p7f_release.py (seed part, unchanged but for the paths, which SITE holds; SITE_JSON replaces values in the rehearsal)."""',
        'Basis: make_p7g_release.py; the action ledger is not a segment any more, its seal digest is an argument (patch_later_release.py)."""'),
    (1, 'if len(sys.argv) == 9:', 'if len(sys.argv) == 10:'),
    (1, 'sys.argv[8]', 'sys.argv[9]'),
    (1, 'def seed(out, ss, p6_manifest, ref_seal, gates_seal, free, fit):', 'def seed(out, ss, p6_manifest, ref_seal, gates_seal, ledger_seal, free, fit):'),
    (1, "    first = dict(base, segment='actions', output=place + 'full_actions', reference=place + 'reference_xy30', reference_seal_sha256=ref_seal)\n", ''),
    (1, "ledger=first['output'], ledger_seal_sha256='SEAL_OF_SEGMENT_0'", "ledger=place + 'full_actions', ledger_seal_sha256=ledger_seal"),
    (1, "zero_gates_seal_sha256='SEAL_OF_SEGMENT_1'", "zero_gates_seal_sha256='SEAL_OF_SEGMENT_0'"),
    (1, "'P7 seed %s: full action ledger, zero gates R and V, ten positive sets; allocator %s'", "'P7 seed %s: zero gates R and V, ten positive sets, from the sealed full action ledger; allocator %s'"),
    (1, 'segments=[first, zero] + sets', 'segments=[zero] + sets'),
    (1, 'echo "{gates_seal}  {GATES}/SEAL.json"', 'echo "{ledger_seal}  {place}full_actions/SEAL.json" | sha256sum -c || {{ echo "STOP ledger seal differs"; exit 2; }}\necho "{gates_seal}  {GATES}/SEAL.json"'),
    (1, 'tmux has-session -t {session} ', "tmux has-session -t '={session}' "),
    (1, 'seed(target, *sys.argv[2:8])', 'seed(target, *sys.argv[2:9])'),
]:
    assert t.count(old) == n, (t.count(old), old)
    t = t.replace(old, new)
out = H / 'code/cl1058/make_later_release.py'
with out.open('xb') as h:
    h.write(t.encode())
print(hashlib.sha256(t.encode()).hexdigest(), out.name)
