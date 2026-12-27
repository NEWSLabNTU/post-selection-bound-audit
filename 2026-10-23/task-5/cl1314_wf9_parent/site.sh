set -eu
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
date -Is
id -u
cd /home/thsxw
for p in WF9-CL1314-a01 WF9-CL1314-a01.entry WF9-CL1314-a01.control; do if test -e "$p" || test -L "$p"; then echo EXISTING_HOLD; exit 20; fi; done
echo "unused exact namespace"
stat -c '%a %U' /home/thsxw
test -w /home/thsxw
for p in cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json /mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl /mnt/evo/thsxw/womd_eval/formal_v1/EXCLUDED_INPUT_WINDOWS.jsonl; do if test -f "$p" && test -r "$p"; then echo "registry present"; else echo "missing $p"; fi; done
cd /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
sha256sum out/build_receipt.json
cd code
sha256sum MANIFEST.sha256 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test "$(sha256sum MANIFEST.sha256 | cut -d' ' -f1)" = ad1f8ebe9d756245c3c0994f5dcf721dc937a1a3fdadf0ed2684660784bb1388
sha256sum -c MANIFEST.sha256
cd /mnt/evo/thsxw/unitraj_av2_v1/repos
sha256sum ScenarioNet/scenarionet/common_utils.py MetaDrive/metadrive/scenario/utils.py MetaDrive/metadrive/scenario/scenario_description.py
df -B1 /home/thsxw
df -i /home/thsxw
