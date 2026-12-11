nvidia-smi -L
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
for p in scenarionet fiona antlr4_python3_runtime progressbar; do
  d=$(ls -d $E/lib/python3.10/site-packages/${p}-*.dist-info 2>/dev/null | head -1); echo "== $p: $d"
  [ -n "$d" ] && { cat "$d/INSTALLER" 2>/dev/null; cat "$d/direct_url.json" 2>/dev/null; echo; grep -m3 -iE '^(Requires-Dist|Name|Version)' "$d/METADATA"; }
done
grep -rlE '^(import|from) (fiona|antlr4|progressbar)' /mnt/evo/thsxw/unitraj_av2_v1/repos/UniTraj 2>/dev/null | head; echo "--- (above: UniTraj files importing fiona/antlr4/progressbar, if repo exists here)"
ls -d /mnt/evo/thsxw/unitraj_av2_v1/repos/* 2>/dev/null | head
