nvidia-smi -L >/dev/null
umask 077
set -o noclobber
cat > /home/thsxw/wf_nuplan_7b_walk_01/service/ex/in_go_project_db875ea3.json <<'JSONEND'
{"pair_sha256": "3e63f66be78d7310b529589c006313868694c6bb1b7607074730e3ec358fe595", "permit_pins": {"142": "d6e6dce4ee7ba79b795ea4815b1f0aaf2c080dbb73ad6b49d8177a0e7ff15ab1", "241": "3a4a6a16b1caebc1c444bd4ef2899907712ee2d8b425cb13b4d819ad6f8d5fb4"}, "public": {"142": {"host": 142, "keys": "59ab1d034afb58abcc643393cc1d966ce9c4978192eb53bdc31f4766d19954723a6d006ae999185b32f4f70ec8c4945a791c2565ae252af705606e9534a8b86d", "spec_sha256": "6da9b036debdc90fd6a774284655f8729db625d05f119948f52efb2999808e64"}, "241": {"host": 241, "keys": "30f957c739d67ddc06ce2e45cdaeccbd5b47ba2f72f390c0a6e6eb22ccea4a4421557259e638c2ba74db01c08233a39f930faa5b0879ad41d7512d945aa5fdbe", "spec_sha256": "6da9b036debdc90fd6a774284655f8729db625d05f119948f52efb2999808e64"}}, "stage": "project"}
JSONEND
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_01/service/cards.py go project /home/thsxw/wf_nuplan_7b_walk_01/service/ex/in_go_project_db875ea3.json 2>&1 | tail -n 12
