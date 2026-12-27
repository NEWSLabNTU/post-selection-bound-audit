nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# read only: the list of rows over the limit of the seed-06 comparison, packed for the PC
O=/home/thsxw/dense_main118_20261214/compare133_20261006/out; sha256sum $O/over.csv; echo B64_BEGIN; xz -9 -c $O/over.csv | base64 -w 200; echo B64_END
