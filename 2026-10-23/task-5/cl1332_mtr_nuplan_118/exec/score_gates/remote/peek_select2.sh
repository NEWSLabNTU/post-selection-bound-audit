nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read only: the four selections in the bound model source, and how the input program chooses map polylines
S=/home/thsxw/cl820/cl823/src/unitraj
test -d $S/models/mtr || exit 1
cd $S/models/mtr
grep -n "topk\|argsort\|sort(\|argmax\|knn_batch" MTR.py motion_utils.py 2>/dev/null | cut -c1-200
sed -n "$(grep -n 'def apply_dynamic_map_collection' MTR.py | cut -d: -f1),+36p" MTR.py
grep -n "topk\|argsort" $S/datasets/base_dataset.py $S/datasets/MTR_dataset.py 2>/dev/null | cut -c1-200
L=$(grep -n "topk_idxs\|topk" $S/datasets/base_dataset.py | head -1 | cut -d: -f1); [ -n "$L" ] && sed -n "$((L-28)),$((L+14))p" $S/datasets/base_dataset.py
grep -n "NUM_OF_ATTN\|MAP_POLYLINES\|CENTER_OFFSET\|max_num_roads\|manually_split\|OFFSET" $S/configs/method/MTR*.yaml $S/configs/config.yaml 2>/dev/null | head -20
echo PEEK_END
