"""run_checks.py: K and D now run in memory (kd_in_memory.py) instead of on the NAS. Made before the scheduler's first completed run; the first text is kept as code/superseded_01/run_checks.py."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'code/run_checks.py'; t = p.read_bytes().decode(); (H / 'superseded_01').mkdir(); (H / 'superseded_01/run_checks.py').open('xb').write(t.encode()); (H / 'superseded_01/make_deploy.py').open('xb').write((H / 'tools/make_deploy.py').read_bytes())
a = t.index("             ('marker', [str(code"); b = t.index("    for name, cmd, res in steps:")
t = t[:a] + "             ('kd', [str(code / 'kd_in_memory.py'), str(code), N, str(w), str(m), str(o), str(s / 'd'), C['arms']], None)]\n" + t[b:]
R = [("K (marker run of entry r4 + readback r2) and D (landed r3) for DenseTNT", "K (marker run of entry r4 + readback r2) and D (landed r3), the last two in memory, for DenseTNT"),
     ("Shard = four programs one after another; K's marker files go to the NAS folder of the config and stay there.", "Shard = two programs one after another; the stand-in rows of K stay in the memory of kd_in_memory.py and end with it."),
     ("Other program failures (NAS, memory)", "Other program failures (memory, a disk)"),
     ("if verdict == 'FAIL' or (rc and any(", "if verdict == 'FAIL' or (name == 'kd' and rc == 3) or (rc and text and any(")]
for x, y in R: assert t.count(x) == 1, x; t = t.replace(x, y)
compile(t, 'r', 'exec'); p.write_bytes(t.encode()); print(hashlib.sha256(t.encode()).hexdigest())
p = H / 'tools/make_deploy.py'; t = p.read_bytes().decode()
R = [("'total_checks.py', 'seed_free.py')}", "'total_checks.py', 'seed_free.py', 'kd_in_memory.py')}"), ("marker_root=O + '/marker'", "marker_root=J + '/marker'"), ("'marker_root': f'{O}/tests/{name}'", "'marker_root': T + '/marker'"), ("f'{J}/tests/{name}'; f", "f'{J}/tests02/{name}'; f"), ("f'tests/{name}/", "f'tests02/{name}/"), ("'tests/eight.txt'", "'tests02/eight.txt'"), ("stand-in: the NAS is gone", "stand-in: the rows cannot be stored"),
     ("Builds scripts/deploy118_01.sh: job folder on 118 with programs, 144 lists, configuration; then the tests", "Builds scripts/deploy118_02.sh: new programs (K and D in memory) and configuration into the job folder, whose first version (K on the NAS, ended by me at 14:04) stays under first_version; then the tests")]
for x, y in R: assert t.count(x) >= 1, x; t = t.replace(x, y)
a = t.index('test -e $J && {{'); b = t.index("cmp $J/code/n0_ledger_r4.py"); lists = '''test -e $J/first_version && {{ echo REFUSED_moved_before; exit 1; }}; test -z "$(pgrep -u "$(id -u)" -f "$J/")" || {{ echo REFUSED_running; exit 1; }}; mkdir $J/first_version; mv -n $J/code $J/config.json $J/WORKERS $J/tests $J/bundle.tgz $J/first_version/
base64 -d > $J/bundle_02.tgz <<'B64'
{base64.encodebytes(B).decode()}B64
echo "{sha(B)}  $J/bundle_02.tgz" | sha256sum -c; tar -xzf $J/bundle_02.tgz -C $J; echo "{sha(L)}  $J/lists/LIST" | sha256sum -c; (cd $J/lists; awk '{{{{print $1"  "$2}}}}' LIST | sha256sum -c --quiet && echo LISTS_OK)
'''
t = t[:a] + lists + t[b:]
for x, y in (('$J/tests/', '$J/tests02/'), ("deploy118_01.sh').open", "deploy118_02.sh').open"), ('# CL1187 section 2 item 2 on 118: puts the all-window check job into a new folder and runs its tests (CPU, 8 small windows).', '# CL1187 section 2 item 2 on 118: second version of the all-window check job (K and D in memory, nothing on the NAS) and its tests (CPU, 8 small windows).')): assert x in t, x; t = t.replace(x, y)
compile(t, 'm', 'exec'); p.write_bytes(t.encode())
