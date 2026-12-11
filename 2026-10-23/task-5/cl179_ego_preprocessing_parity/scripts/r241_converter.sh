# CL179: read-only. Print the ScenarioNet nuPlan converter that CL133 pulled from 243 (commit d4acdb5f).
set -u
F=/home/thsxw/cl133/src/ScenarioNet/scenarionet/converter/nuplan/utils.py
sha256sum "$F"
stat -c '%s %y' "$F"
echo '=====BEGIN utils.py'
cat "$F"
echo '=====END'
