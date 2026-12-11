# CL436 supplement 11, item J, read-only: where the WOMD protos state their unit.
B=/mnt/evo/thsxw/womd_probe
echo "== proto sources under the probe environment"
find $B/env_stage0_py39_plan2 $B/env_stage0_py39 $B/src $B/sources -name 'map.proto' -o -name 'scenario.proto' 2>/dev/null | while read -r p; do
  echo "-- $(sha256sum "$p")"
  grep -n -i -E "meter|center_x|center_y" "$p"
done
echo "== installed scenarionet proto directory"
d=$B/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet/converter/waymo/waymo_protos
if [ -d $d ]; then ls $d; else echo "ABSENT $d"; fi
echo "== end"
