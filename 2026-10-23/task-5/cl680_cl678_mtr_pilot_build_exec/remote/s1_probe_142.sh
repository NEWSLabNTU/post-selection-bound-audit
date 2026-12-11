nvidia-smi
set -u
echo "CLOCK $(date -Iseconds)"
echo "ARCH $(uname -m)"
echo "NPROC $(nproc)"
grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
echo "LOADAVG $(cat /proc/loadavg)"
echo "SESSIONS $(who | wc -l)"
who | awk '{print "SESSION_USER", $1}' | sort | uniq -c
echo 'TOP_CPU (user pcpu pmem comm)'
ps -eo user,pcpu,pmem,comm --sort=-pcpu | head -12
df -B1 --output=source,size,used,avail,pcent,target /tmp3 /home
echo "TOOLS nice=$(command -v nice) ionice=$(command -v ionice) gnu_time=$(ls /usr/bin/time 2>&1)"
PY=/home/thsxw/cl464/venv310/bin/python
echo "ENV_PY $PY $($PY -V 2>&1)"
ROOT=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
echo "UNITRAJ_ROOT $ROOT $(readlink -f $ROOT)"
for f in unitraj/datasets/base_dataset.py unitraj/datasets/MTR_dataset.py unitraj/datasets/wayformer_dataset.py unitraj/datasets/common_utils.py unitraj/datasets/types.py unitraj/datasets/__init__.py unitraj/utils/visualization.py unitraj/configs/config.yaml unitraj/configs/method/MTR.yaml unitraj/configs/method/wayformer.yaml; do
  echo "SRC $(sha256sum $ROOT/$f 2>&1)"
done
echo "SITE_PKGS $($PY -I -B -c 'import metadrive,scenarionet,h5py,numpy,omegaconf; print(metadrive.__file__, scenarionet.__file__, h5py.__version__, numpy.__version__, omegaconf.__version__)' 2>&1 | tail -1)"
echo 'OWN_PROCS (pid ppid etimes stat pcpu rss args)'
ps -u thsxw -o pid,ppid,etimes,stat,pcpu,rss,args | cut -c1-300
echo 'GPU_APPS'
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
echo "CLOCK_END $(date -Iseconds) LOADAVG_END $(cat /proc/loadavg)"
