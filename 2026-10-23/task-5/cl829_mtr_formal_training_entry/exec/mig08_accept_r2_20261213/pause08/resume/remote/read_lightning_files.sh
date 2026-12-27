nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# read only: two Lightning source files 142 trains with, whole, for reading on the PC
P=/home/thsxw/cl464/venv310/lib/python3.10/site-packages/pytorch_lightning
for f in loops/fit_loop.py loops/training_epoch_loop.py loops/loop.py; do sha256sum $P/$f; echo "BEGIN $f"; base64 -w0 $P/$f; echo; echo "END $f"; done
