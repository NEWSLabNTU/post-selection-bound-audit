nvidia-smi
set -eu
date -Is
D=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
test ! -e "$D/RELEASE_S08.json"
cat > "$D/RELEASE_S08.json.part" <<'J'
{"config_sha256": "775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc", "launcher_sha256": "89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded", "release_doc": "rehearsal_release_02\\good.md", "release_doc_sha256": "52efd77dbea78d6ecf8483dd41831ec0e3d4706cb323bf3c946341c08d5bbf16", "schema": "cl1017-19-mtr-release-v1", "seed": 20261008}
J
mv "$D/RELEASE_S08.json.part" "$D/RELEASE_S08.json"
sha256sum "$D/RELEASE_S08.json"
sleep 20
tail -n 3 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08/chain.log
echo RELEASE_PLACED
