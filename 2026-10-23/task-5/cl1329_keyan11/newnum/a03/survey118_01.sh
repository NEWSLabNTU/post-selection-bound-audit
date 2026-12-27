# Research 11, 118, READ-ONLY survey for the DenseTNT K6 new number. Creates nothing, starts nothing,
# stops nothing. Names and sizes only inside the custody folders; no record or table is opened.
set -u
date '+%Y-%m-%d %H:%M:%S %z'
hostname
PY=/home/thsxw/cl820/cl823/venv/bin/python
echo "== interpreter of the a02 118 side"
readlink -f $PY
sha256sum "$(readlink -f $PY)"
echo "== custody parent (names)"
ls -la /mnt/renegade/thsxw/ | head -60
echo "== a02 root (names)"
ls -la /mnt/renegade/thsxw/DenseTNT_CL1324_E9_a02/
echo "== journal folder (mode, names)"
stat -c '%a %U %n' /mnt/renegade/thsxw/DenseTNT_CL1312_AB
ls /mnt/renegade/thsxw/DenseTNT_CL1312_AB | head -120
echo "== load"
uptime
ps -eo pid,user,pcpu,pmem,rss,etime,comm --sort=-pcpu | head -8
grep -E 'MemAvailable|SwapTotal' /proc/meminfo
echo "== own folder: compiled routine of the 118 synthetic trees"
cd /home/thsxw/k11_k6sim
DEV=cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
ls -l treeS1/$DEV/cl298/menu28.so treeS1/$DEV/cl298/menu28.c
sha256sum treeS1/$DEV/cl298/menu28.so treeS1/$DEV/cl298/menu28.c
gcc --version | head -1
ldd --version | head -1
date '+%Y-%m-%d %H:%M:%S %z'
