nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: how the encoder picks the neighbours of each token (source text only)
cd /home/thsxw/cl820/cl823/src/unitraj/models/mtr
sed -n 95,300p MTR.py
echo ======KNN
sed -n 1,120p ops/knn/knn_utils.py
ls ops/knn ops/knn/src
echo PEEK_DONE
