nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: source of the neighbour search and of the polyline choice in the decoder
cd /home/thsxw/cl820/cl823/src/unitraj/models/mtr
cat ops/knn/src/knn_gpu.cu | sed -n 1,260p
echo =====DEC
grep -n "topk\|knn\|sort(" MTR.py *.py | sort -u | head -30
grep -n "NUM_OF_ATTN_NEIGHBORS\|USE_LOCAL_ATTN\|NUM_OF_MAP_POLYLINES\|CENTER_OFFSET_OF_MAP" -r /home/thsxw/cl820/cl823/src/unitraj/configs/method/MTR*.yaml | head
echo PEEK_DONE
