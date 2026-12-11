nvidia-smi -L >/dev/null
cd /mnt/disk1/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2 && nice -n 19 ionice -c2 -n7 sha256sum $(ls | sort | grep -v '^0.h5$')
