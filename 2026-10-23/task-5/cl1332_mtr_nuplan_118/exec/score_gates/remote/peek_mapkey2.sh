nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
S=/home/thsxw/cl820/cl823/src/unitraj
test -d $S/datasets || exit 1
sha256sum $S/datasets/base_dataset.py
sed -n 822,960p $S/datasets/base_dataset.py
grep -n "manually_split\|get_map_data\|get_manually" $S/datasets/base_dataset.py
echo MAPKEY2_END
