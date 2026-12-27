set -eu
cd /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/converter/nuplan
sha256sum utils.py
grep -nE 'sdc|SDC|EGO|object_id|scenario_id|metadata|ego_id|^def convert_nuplan|SD.ID|ego_vehicle|[\"'\'']ego[\"'\'']' utils.py
