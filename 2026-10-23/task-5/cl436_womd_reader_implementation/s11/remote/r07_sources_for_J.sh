UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj
SN=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet
echo "== digests"
sha256sum $UR/datasets/base_dataset.py $UR/datasets/common_utils.py $UR/datasets/autobot_dataset.py $UR/models/autobot/autobot.py
sha256sum /home/thsxw/cl131/cl196_womd_stage0/window_candidates_stage0_v2.py $SN/common_utils.py $SN/converter/waymo/utils.py
echo "== converter: positions and heading"
grep -nE "center_x|center_y|center_z|heading|WOMD|meters|metre|scale|coordinate" $SN/converter/waymo/utils.py | head -40
echo "== base_dataset: target selection, current index, transform"
grep -nE "only_train_on_ego|tracks_to_predict|current_time_index|sdc_track_index|map_center" $UR/datasets/base_dataset.py | head -40
sed -n '676,700p' $UR/datasets/base_dataset.py | cat -n
echo "== rotation"
sed -n '99,150p' $UR/datasets/common_utils.py
echo "== model: output and loss"
sed -n '150,168p' $UR/models/autobot/autobot.py
sed -n '326,400p' $UR/models/autobot/autobot.py
echo "== copies deployed for the formal forward, by name"
find /home/thsxw/cl131 /home/thsxw/womd_eval -maxdepth 4 \( -name forward_cl250_r3.py -o -name forward_cl250_s3.py -o -name prepare_inputs_cl250.py -o -name convert_shards_cl250.py \) -exec sha256sum {} + 2>/dev/null
