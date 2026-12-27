nvidia-smi -L >/dev/null
umask 077
set -o noclobber
cat > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/in_go_project_a85fdefb.json <<'JSONEND'
{"pair_sha256": "c413145f3c004390ec65861e4c2b4aec2b7980cbe3139bea0c7e6604d2a1f975", "permit_pins": {"142": "d6e6dce4ee7ba79b795ea4815b1f0aaf2c080dbb73ad6b49d8177a0e7ff15ab1", "241": "3a4a6a16b1caebc1c444bd4ef2899907712ee2d8b425cb13b4d819ad6f8d5fb4"}, "public": {"142": {"host": 142, "keys": "c0186a3425a1d577abfd3ed80d19686ed3fb8e3298b18c20e377629b083b680f286e3bb5163470f231b1d4d99777297d3cf8324a09a08d5f5334ff6d521eec81", "spec_sha256": "6c5644c882e036a99a73b8f8969e76a46020f16e24a9c4a504a1c50582fd3fec"}, "241": {"host": 241, "keys": "a27113cd144f668c1b83c5ead590469c9a97c3a464252af7bb79d3a47cab6063d1e6d36705f8b715422e57c4cb7058463380dd641c07bb8b32b1263257f1e8c7", "spec_sha256": "6c5644c882e036a99a73b8f8969e76a46020f16e24a9c4a504a1c50582fd3fec"}}, "stage": "project"}
JSONEND
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py go project /home/thsxw/wf_nuplan_7b_walk_01/service/ex/in_go_project_a85fdefb.json 2>&1 | tail -n 12
