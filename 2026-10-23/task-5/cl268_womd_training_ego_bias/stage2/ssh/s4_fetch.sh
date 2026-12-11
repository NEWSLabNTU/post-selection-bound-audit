nvidia-smi
# CL268 stage 2: fetch the open outputs only.  Sealed files: names, permissions, sizes and SHA-256 only (never opened).
O=/mnt/evo/thsxw/womd_train/cl268_trbias/stage2; LG=$O/logs; V=/home/thsxw/cl131/cl268_trbias/v2; S=/home/thsxw/cl131/cl268_trbias/stage2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds
for f in ckptcheck.started ckptcheck.done ckptcheck.rc run.started run.done run.rc; do test -f $LG/$f && echo "$f: $(cat $LG/$f)"; done
echo "=== whitelist check"
cd $V/code && CL268_TEST_ROOT=$O/logs PYTHONDONTWRITEBYTECODE=1 $PY -B - <<'PY'
import os, re, sys
sys.argv = ['x']
import test_cl268 as T
L = '/mnt/evo/thsxw/womd_train/cl268_trbias/stage2/logs/'
for nm in ('ckptcheck', 'run'):
    p = L + nm + '.stderr'
    if not os.path.exists(p):
        continue
    lines = open(p, errors='replace').read().splitlines()
    bad = [x for x in lines if not T.line_ok(x)]
    print(nm, 'stderr lines', len(lines), 'non-whitelisted', len(bad), 'stdout bytes', os.path.getsize(L + nm + '.stdout'))
    for x in bad[:20]:
        print('  masked:', re.sub(r'\d', '#', x)[:200])
PY
echo "=== run_stage2.log"; cat $LG/run_stage2.log
echo "=== stage-2 deploy files"; sha256sum $S/config_cl268_stage2.json $S/run_stage2.sh; cat $S/GPU_SELECTED.txt
echo "=== sealed (names / mode / size / sha only)"
stat -c '%a %U %n' $O/sealed
stat -c '%a %U %s %n' $O/sealed/*
sha256sum $O/sealed/RECORDS.npz $O/sealed/GATE_VALUES.json $O/sealed/SEALED_SHA256SUMS.txt
(cd $O/sealed && sha256sum -c SEALED_SHA256SUMS.txt)
echo "=== open files"
sha256sum $O/CKPT_CHECK.json $O/open/* $LG/*.stderr
for f in $O/CKPT_CHECK.json $O/open/GATES.json $O/open/V0_PROFILE.json $O/open/INVENTORY.json $LG/ckptcheck.stderr $LG/run.stderr; do
  echo "=== FILE $f"; cat $f; echo
done
du -sb $O
df -B1 --output=avail /mnt/evo | tail -1
echo "=== end"
