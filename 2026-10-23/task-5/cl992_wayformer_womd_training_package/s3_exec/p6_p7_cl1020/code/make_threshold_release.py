"""CL1020-31 section 1: threshold T from the probe output; new release JSON = draft B with two values changed; placing script."""
import difflib, hashlib, json, math, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
probe = (D / 'records/PROBE_CUDA_CONTEXT_console.txt').read_text(encoding='utf-8')
values = [float(x) for x in re.findall(r'^PROBE repeat_\d .*context_mib ([0-9.]+)', probe, re.M)]
assert len(values) == 3 and len(set(values)) == 1 and 'PROBE_RC 0' in probe
C = values[0]; T = math.ceil((26620 + C + 256) / 16) * 16
print('C', C, 'raw', 26620 + C + 256, 'T', T)
assert T <= 27984
old = (D / 'release_s06/RELEASE_DRAFT_B_OURS_ABSENT_FREE.json').read_bytes()
text = old.decode()
new = text
for a, b in (('"min_free_mib": 28000', '"min_free_mib": %d' % T),
             ('"release": "CL1020-30 P7 seed 06, segment 1: formal xy30 reference"', '"release": "CL1020-31 P7 seed 06, segment 1: formal xy30 reference"')):
    assert new.count(a) == 1; new = new.replace(a, b)
x, y = json.loads(text), json.loads(new)
assert {k for k in x if x[k] != y[k]} == {'card', 'release'} and x['card']['rule'] == y['card']['rule']
data = new.encode(); sha = hashlib.sha256(data).hexdigest(); osha = hashlib.sha256(old).hexdigest()
out = D / 'release_s06_t'; out.mkdir()
name = 'RELEASE_P7_S06.json'
(out / name).write_bytes(data); side = ('%s  %s\n' % (sha, name)).encode(); (out / (name + '.sha256')).write_bytes(side)
(out / 'RELEASE_DRAFT_B_to_T.diff').write_bytes(''.join(difflib.unified_diff(text.splitlines(True), new.splitlines(True), 'RELEASE_DRAFT_B_OURS_ABSENT_FREE.json', name)).encode())
(out / 'replace_release_241.sh').write_bytes(('''# CL1020-31 section 1.4: archive the placed pair as .r1_28000, then mv the new JSON and then its sidecar into place
set -u
nvidia-smi
date '+%%F %%T %%z'
cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020 || exit 1
if grep -q '"kind": "launch"' waiter_s06/events.jsonl; then echo "STOP segment 1 already launched"; exit 2; fi
cd RELEASE || exit 1
echo "%s  RELEASE_P7_S06.json" | sha256sum -c || exit 3
for x in RELEASE_P7_S06.json RELEASE_P7_S06.json.sha256; do [ ! -e "$x.r1_28000" ] && cp -p "$x" "$x.r1_28000" && cmp "$x" "$x.r1_28000" || exit 4; done
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY' || exit 5
open('RELEASE_P7_S06.json.tmp_t', 'xb').write(bytes.fromhex('%s'))
open('RELEASE_P7_S06.json.sha256.tmp_t', 'xb').write(bytes.fromhex('%s'))
PY
echo "%s  RELEASE_P7_S06.json.tmp_t" | sha256sum -c || exit 6
mv RELEASE_P7_S06.json.tmp_t RELEASE_P7_S06.json && mv RELEASE_P7_S06.json.sha256.tmp_t RELEASE_P7_S06.json.sha256; echo "MV_RC $?"
sha256sum -c RELEASE_P7_S06.json.sha256
ls -l; cat RELEASE_P7_S06.json
sleep 45
tail -n 3 ../waiter_s06/events.jsonl
ps -o pid,etimes -p 260014
date '+%%F %%T %%z'
''' % (osha, data.hex(), side.hex(), sha)).encode())
print('old', osha); print('new', sha)
