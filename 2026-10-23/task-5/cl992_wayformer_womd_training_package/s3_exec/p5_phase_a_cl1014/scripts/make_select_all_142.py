"""CL1014-04 step 2c: select_all_142.sh = select32_142_venv310.sh without the 32-record cut, so it prints the digests of
every ego-centred training record of shard 00008 in rule order (RULE_P4_32_RECORDS steps 1-3, 5)."""
import hashlib, pathlib
here = pathlib.Path(__file__).resolve().parent
src = (here / 'select32_142_venv310.sh').read_bytes()
assert hashlib.sha256(src).hexdigest() == 'd192e2d8ef22ce0a319470fa47818980753b56c46ee86b44542f5bb564adb1d2'
for a, b in ((b"        if len(chosen) == 32:\n            break\n", b""),
             (b"    if len(chosen) < 32:\n        print('STOP_FEWER_THAN_32', len(chosen)); raise SystemExit(5)\n",
              b"    print('ALL_EGO_RECORDS', len(chosen))\n"),
             (b"# CL1014-01 P4, 142 read-only:", b"# CL1014-04 step 2c (all ego-centred records, no 32 cut), from CL1014-01 P4, 142 read-only:")):
    assert src.count(a) == 1, a
    src = src.replace(a, b)
(here / 'select_all_142.sh').write_bytes(src)
print('select_all_142.sh', hashlib.sha256(src).hexdigest())
