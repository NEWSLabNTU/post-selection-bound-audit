# step B3: start lines placed, then the cases one after another, each through its own caller in the formal order
R=/home/thsxw/cl131/cl1005_multiobj/heldout; umask 077
nvidia-smi --query-gpu=index,memory.free,memory.used --format=csv,noheader -i 0
df -B1 --output=target,avail /home /mnt/evo
