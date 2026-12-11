set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
set -C
umask 077
ionice -c 2 -n 7 cat sample1024/0.h5.chunk0 sample1024/0.h5.chunk1 sample1024/0.h5.chunk2 sample1024/0.h5.chunk3 > sample1024/0.h5
ionice -c 2 -n 7 cat sample1024/file_list.pkl.chunk0 > sample1024/file_list.pkl
printf '%s  %s\n' bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8 sample1024/0.h5 | ionice -c 2 -n 7 sha256sum -c -
printf '%s  %s\n' f3ef008b1b0f48c9badf42ed1460cff2c93f42f66d71671c37541fc84f840756 sample1024/file_list.pkl | ionice -c 2 -n 7 sha256sum -c -
