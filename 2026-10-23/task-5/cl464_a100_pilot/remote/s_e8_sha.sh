nvidia-smi -L >/dev/null
D=/tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2
ls -la --time-style=full-iso $D
fincore $D/0.h5 | tail -1
cd $D && time sha256sum $(ls | sort)
