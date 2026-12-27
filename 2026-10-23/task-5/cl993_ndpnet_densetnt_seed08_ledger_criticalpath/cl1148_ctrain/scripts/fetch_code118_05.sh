nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only: the upstream agent feature function, and every use of the split in it.
N=/home/thsxw/ndpnet_womd_prep_20261202/ndpnet/executor; sed -n 1,58p $N/build_training_scene_graph.py; for f in $(grep -rl "def get_agent_features" --include=*.py $N | grep -v torch_geometric); do echo "##### $f"; sha256sum $f; grep -n "self.split\|_agent_historical\|dim\b" $f | head -20; sed -n '/def get_agent_features/,/^    def get_map_features/p' $f | head -190; done
