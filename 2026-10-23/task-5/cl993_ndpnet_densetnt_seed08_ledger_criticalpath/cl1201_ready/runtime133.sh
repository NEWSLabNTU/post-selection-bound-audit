set -eu
cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
date -Is;df -B1 /mnt/p5plus; cat venv/pyvenv.cfg
ls -l venv/bin/python*
cd venv/lib/python3.10/site-packages
ls -d *.dist-info | paste -sd ' '
du -sb nvidia/*; find torch torch_cluster torch_scatter torchvision torchvision.libs triton nvidia/cudnn nvidia/nccl -type l | head
date -Is
