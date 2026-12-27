nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only: the NDPNet agent feature code (what depends on split and horizon) and the roster rule.
N=/home/thsxw/ndpnet_womd_prep_20261202; sha256sum $N/ndpnet/executor/build_training_scene_graph.py $N/shared/womd_roster.py
echo "##### roster"; cat $N/shared/womd_roster.py; echo "##### graph"; grep -n "split\|num_future\|num_hist\|num_steps" $N/ndpnet/executor/build_training_scene_graph.py; echo "##### agent"; sed -n '/def get_agent_features/,/def get_map_features/p' $N/ndpnet/executor/build_training_scene_graph.py
