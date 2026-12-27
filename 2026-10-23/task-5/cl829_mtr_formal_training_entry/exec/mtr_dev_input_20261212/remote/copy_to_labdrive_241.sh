nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
umask 077
S=/home/thsxw/cl829_mtr_dev_input_20261212/all_01
T=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
grep -c ' /home/thsxw/labdrive_home .*fuse.sshfs thsxw@140.112.28.100:/home' /proc/self/mountinfo
df -B1 --output=avail /home/thsxw/labdrive_home | tail -1
test -e $S/RESULT.json || { echo NOT_FINISHED; exit 9; }
test ! -e $T || { echo EXISTS; exit 9; }
cat > /home/thsxw/cl829_mtr_dev_input_20261212/copy_01.sh <<'IN'
set -eu
S=/home/thsxw/cl829_mtr_dev_input_20261212/all_01
T=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
date -Is
mkdir $T
cp -r $S/windows $T/windows
cp $S/WINDOWS.jsonl $S/RESULT.json $T/
date -Is
(cd $S && find windows -type f | LC_ALL=C sort | xargs sha256sum) > /home/thsxw/cl829_mtr_dev_input_20261212/FILES_SHA256.txt
wc -l /home/thsxw/cl829_mtr_dev_input_20261212/FILES_SHA256.txt
cp /home/thsxw/cl829_mtr_dev_input_20261212/FILES_SHA256.txt $T/
(cd $T && sha256sum -c --quiet FILES_SHA256.txt && echo COPY_DIGESTS_OK)
date -Is
echo COPY_DONE
IN
setsid nice -n 19 bash /home/thsxw/cl829_mtr_dev_input_20261212/copy_01.sh > /home/thsxw/cl829_mtr_dev_input_20261212/copy_01.log 2>&1 < /dev/null &
sleep 25
cat /home/thsxw/cl829_mtr_dev_input_20261212/copy_01.log; ls $T/windows | wc -l
echo COPY_STARTED
