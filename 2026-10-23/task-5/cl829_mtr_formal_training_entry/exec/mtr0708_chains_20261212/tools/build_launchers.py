"""Derive the seed 07 / 08 formal launchers from the released seed-06 launcher launch_06_nas_a0002.py (0d10b05b): constants,
the device admission of seed 08 (GPU0 MIG instance) and nothing else.  usage: python -B tools/build_launchers.py OUT_DIR"""
import difflib
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[4]
SRC = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/launch_06_nas_a0002.py'
CFG = T5 / 'cl829_mtr_formal_training_entry/exec/nuplan_mig08_acceptance_20261206/configs/r2'
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = SRC.read_bytes()
assert sha(raw) == '0d10b05b48a03886ceac2c76661a27e646ecabd63d4773a62bf7a8166bc5d636'
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)
for ss, seed in (('07', 20261007), ('08', 20261008)):
    s = raw.decode()

    def rep(a, b, n=1):
        global s
        assert s.count(a) == n, (ss, s.count(a), a)
        s = s.replace(a, b)
    name = 'MTR_NUPLAN_S%d_CANDIDATE.json' % seed
    rep('CL829 nuPlan 06 control entry.', 'CL829 nuPlan %s control entry.' % ss)
    rep("ID = 'cl829-mtr-nuplan-s20261006'", "ID = 'cl829-mtr-nuplan-s%d'" % seed)
    rep("ATTEMPT = ID + '-a0002'", "ATTEMPT = ID + '-a0001'")
    rep("CTRL / 'MTR_NUPLAN_S20261006_NAS_A0002.json'", "CTRL / '%s'" % name)
    rep('844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24', sha((CFG / name).read_bytes()))
    rep("short_tmp = ROOT / 'tmp-n06-a2'", "short_tmp = ROOT / 'tmp-n%s-a1'" % ss)
    if ss == '08':
        rep("UUID = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'", "UUID = 'GPU-d675772b-2b14-5155-8855-14786b425f58'\nMIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'")
        rep("query=['nvidia-smi','-i','1']", "query=['nvidia-smi','-i','0']")
        rep("    free=shutil.disk_usage(ROOT).free\n", "    instances=subprocess.check_output(['nvidia-smi','-L'],text=True)\n    free=shutil.disk_usage(ROOT).free\n")
        rep("save('admission.json',dict(time=utc(),card=card,apps=apps,", "save('admission.json',dict(time=utc(),card=card,apps=apps,mig_listed='MIG 7g.40gb     Device  0: (UUID: '+MIG+')' in instances,")
        rep("if card[:4]!=[UUID,'00000001:01:00.0','NVIDIA A100-PCIE-40GB','Disabled'] or int(card[5])!=0 or apps",
            "if card[:4]!=[UUID,'00000000:01:00.0','NVIDIA A100-PCIE-40GB','Enabled'] or int(card[4])>64 or 'MIG 7g.40gb     Device  0: (UUID: '+MIG+')' not in instances or apps")
    b = s.encode()
    f = out / ('launch_%s_a0001.py' % ss)
    f.write_bytes(b)
    compile(s, str(f), 'exec')
    print(sha(b), f.name)
    print('\n'.join(difflib.unified_diff(raw.decode().splitlines(), s.splitlines(), 'launch_06_nas_a0002.py', f.name, n=0, lineterm='')))
