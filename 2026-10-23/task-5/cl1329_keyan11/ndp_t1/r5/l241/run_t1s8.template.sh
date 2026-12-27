# NDPNet T1 241 whole chain with the early seal, attempt r08 (research 11, 2026-12-24; r08 version of
# run_t1s7.template.sh: kit 05 with entry37 and seal37, after r07's seals were all refused by seal36; names only; SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md
# 43ab8a21 section 2; owner ruling 12-24 ORDER_OWNER_R07_NOW_20261224.md: "整链现在就续跑，不等 S5", 10-minute means,
# retry for cores every 10 minutes on 241, after a rule stop start only after every S5 lane has exited; "首读没有批").
# Throwaway root r08 (r05, r06 and r07 roots stay as they are), never the real attempt, synthetic truth (the S5
# background recipe) on the real label-free inputs, T1 entry r7 (entry37 with seal37), kit 05, the real launcher t1/t1_outer.py;
# as r03: addendum present, policy budgets 1 2 3, timing 200 steps per learned policy, worker bytes 32 GiB.
# This script, sent once with ssh_log.py --allow-term-own: host and name checks (r08, r09 and the real root absent, r03
# present, no supervisor running) -> r08 root with admin, journal and launch -> the two archives (digest checked) ->
# the supervisor text as launch/sup.sh (digest checked) -> starts it detached (nohup setsid, nice 19, idle I/O class)
# -> reads back after 60 s.  Everything after that is the supervisor's (see its header): unpack, cores, the S5 base,
# session, refusals, dry run, the chain, the S5 checks, the rule stop and r09.
# Deletes nothing, signals nothing here, touches no S5 or MTR file or process and no earlier rehearsal root.
set -u
umask 077
P01_TGZ=__P01_TGZ__
KIT_TGZ=__KIT_TGZ__
R8=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
R9=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r09
R3=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r03
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
free -g | head -2
df -Pk /home | tail -1
echo "STEP names"
for D in "$R8" "$R9" "$RF"; do if [ -e "$D" ]; then echo "EXISTS $D"; else echo "ABSENT $D"; fi; done
if [ -e "$R8" ] || [ -e "$R9" ] || [ -e "$RF" ]; then echo "STOP a root name exists"; exit 3; fi
if [ ! -d "$R3/restricted" ]; then echo "STOP r03 output absent"; exit 3; fi
echo "R03 present"
if pgrep -f 'cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r0[0-9]/launch/sup\.sh' > /dev/null; then echo "STOP a supervisor runs"; exit 3; fi
echo "STEP dirs"
mkdir -m 700 "$R8" || { echo "STOP mkdir $R8"; exit 3; }
mkdir -m 700 "$R8/admin" "$R8/journal" "$R8/launch" || { echo "STOP mkdir subdirs"; exit 3; }
echo "STEP archives"
printf '%s' '__B64_P01__' | base64 -d > "$R8/launch/p01.tgz"
printf '%s' '__B64_KIT__' | base64 -d > "$R8/launch/t1.tgz"
G1=$(sha256sum "$R8/launch/p01.tgz" | awk '{print $1}')
G2=$(sha256sum "$R8/launch/t1.tgz" | awk '{print $1}')
echo "TGZ $G1 $G2"
if [ "$G1" != "$P01_TGZ" ] || [ "$G2" != "$KIT_TGZ" ]; then echo "STOP tgz digest"; exit 5; fi
echo "STEP supervisor"
cat > "$R8/launch/sup.sh" <<'SUPEOF'
__SUP__SUPEOF
GS=$(sha256sum "$R8/launch/sup.sh" | awk '{print $1}')
echo "SUP_SHA $GS"
if [ "$GS" != "__SUP_SHA__" ]; then echo "STOP supervisor digest"; exit 5; fi
cd "$R8" || exit 5
nohup setsid nice -n 19 ionice -c3 bash "$R8/launch/sup.sh" > "$R8/launch/sup.txt" 2>&1 < /dev/null &
echo "SUP_STARTED pid=$! $(date '+%F %T')"
sleep 60
echo "STEP readback $(date '+%F %T')"
ps -eo pid,ppid,psr,ni,etime,args | grep -F "$R8/" | grep -v grep | cut -c1-250
cat "$R8/launch/sup.txt"
date '+DATE %F %T %z'
