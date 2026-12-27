nvidia-smi
set -eu
date -Is
D=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
test ! -e "$D/RELEASE_S08.json"
cat > "$D/RELEASE_S08.json.part" <<'J'
{"config_sha256": "775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc", "launcher_sha256": "89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded", "release_doc": "D:/Codex/2026-10-23/task-5/cl1017_ndp08_243_and_118_reuse/RELEASE_CL1017_20_MTR0708_TRAINING.md", "release_doc_sha256": "e1e65425563191422ebbb74e9b18704f74666a16b22f9e47abac8047c7040d5c", "schema": "cl1017-19-mtr-release-v1", "seed": 20261008}
J
mv "$D/RELEASE_S08.json.part" "$D/RELEASE_S08.json"
sha256sum "$D/RELEASE_S08.json"
sleep 20
tail -n 3 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08/chain.log
echo RELEASE_PLACED
