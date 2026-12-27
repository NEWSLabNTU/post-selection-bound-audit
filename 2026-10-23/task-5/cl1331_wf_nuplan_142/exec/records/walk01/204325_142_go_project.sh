nvidia-smi -L >/dev/null
umask 077
set -o noclobber
cat > /tmp3/thsxw_wf/wf1206_walk_01/service/ex/in_go_project_eaa61259.json <<'JSONEND'
{"pair_sha256": "e1b0190da232c68c8279037d4f6ab1ddfd8bd3f1130137283becdbb918280287", "permit_pins": {"142": "d6e6dce4ee7ba79b795ea4815b1f0aaf2c080dbb73ad6b49d8177a0e7ff15ab1", "241": "3a4a6a16b1caebc1c444bd4ef2899907712ee2d8b425cb13b4d819ad6f8d5fb4"}, "public": {"142": {"host": 142, "keys": "7f73105b02e062bbd94ef9af9620761e5c2aec7b9338bd525e08004aa909781241da59a8d46f097fc724286e553303d6c35f4eac795eda3e7f32cf71018be903", "spec_sha256": "fa4cecbe534127bc3a70fe76ee4907f540e5e47662832ebbd6af7874f397b6a5"}, "241": {"host": 241, "keys": "eb5b63cc701b3b49849288748e5854ce990388628b401ea54ce1a0edd2ad8b6b1db97cf645e20cbf98819f7f330b52b317f7e12eaeaed43a16ffed0d953f1c8f", "spec_sha256": "fa4cecbe534127bc3a70fe76ee4907f540e5e47662832ebbd6af7874f397b6a5"}}, "stage": "project"}
JSONEND
CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_01/service/cards.py go project /tmp3/thsxw_wf/wf1206_walk_01/service/ex/in_go_project_eaa61259.json 2>&1 | tail -n 12
