nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
# CPU stand-in rehearsal, detached, low priority; writes only under mtr0708_resume/rehearsal_01
P=/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1
W=/tmp3/thsxw_mtr_formal/mtr0708_resume/rehearsal_01
test ! -e "$W" || { echo EXISTS; exit 1; }
df -B1 /tmp3 | tail -1
setsid nice -n 19 /usr/bin/python3 -I -S -B $P/tools/rehearse_resume.py --package $P --work $W > ${W}_out.txt 2>&1 < /dev/null &
sleep 25
date -Is
cut -c1-600 ${W}_out.txt
