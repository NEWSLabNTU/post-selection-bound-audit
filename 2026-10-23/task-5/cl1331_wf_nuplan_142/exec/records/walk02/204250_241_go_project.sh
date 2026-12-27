nvidia-smi -L >/dev/null
umask 077
set -o noclobber
cat > /home/thsxw/wf_nuplan_7b_walk_02/service/ex/in_go_project_8adbfe50.json <<'JSONEND'
{"pair_sha256": "3509f86598d26926e32bfbe46af09be8c7ccdf8b6f0623ed37d2d252d743c3b5", "permit_pins": {"142": "50ccfb7e2c40973a3f094da490a6b4b06f4dcdf2069f19f191c0c4d08ddc663b", "241": "25e01502ca4f14687ae103f8f7d4fee4345efb38a74ead3a041953764613b8b1"}, "public": {"142": {"host": 142, "keys": "8be95da069a8caac875e3c7a884302032c61045da84ae66b28e88c2958954122b391cd46a94b30bd9938add7f549c2c07d59580c76edc7e2ceada34a8e818cd2", "spec_sha256": "ffab6c5aebfcc91c3ca7d8bad1014201fb75db2303ed11f96df536dab27127af"}, "241": {"host": 241, "keys": "cb4fe29ec7da920a575ed4fd3bef45b11f8017f891405f7e70e0ddfed72aa6126bf8b8d90f14be2ff0d1cf206d1a822c05740ce4a801dddf02853cc197dd6e35", "spec_sha256": "ffab6c5aebfcc91c3ca7d8bad1014201fb75db2303ed11f96df536dab27127af"}}, "stage": "project"}
JSONEND
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/cards.py go project /home/thsxw/wf_nuplan_7b_walk_02/service/ex/in_go_project_8adbfe50.json 2>&1 | tail -n 12
