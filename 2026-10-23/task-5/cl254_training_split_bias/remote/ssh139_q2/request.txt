date -Iseconds; hostname
B=/mnt/wd/thsxw/unitraj_av2_v1
ls $B; ls $B/data; ls $B/data/h5_trainorder
ls -la $B/data/h5_trainorder/train-s02-batch-0001-autobot-full | head
du -sh $B/data/h5_trainorder 2>/dev/null
echo "--- env"
PY=$B/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -c "import sys, torch, numpy, h5py; print(sys.version); print('torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version(), 'numpy', numpy.__version__, 'h5py', h5py.__version__)"
$PY -c "import omegaconf; print('omegaconf', omegaconf.__version__)"
echo "--- autobot / UniTraj"
nice -n 19 ionice -c2 -n7 find $B /home/thsxw -maxdepth 8 -name 'autobot.py' 2>/dev/null | head
nice -n 19 ionice -c2 -n7 find $B /home/thsxw -maxdepth 8 -name '*.ckpt' 2>/dev/null | head
lscpu | grep -E 'Model name' | head -1
