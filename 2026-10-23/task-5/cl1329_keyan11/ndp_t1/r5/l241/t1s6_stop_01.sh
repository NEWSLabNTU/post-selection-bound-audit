# Stop the NDPNet T1 241 rehearsal chain r06 (research 11, 2026-12-24; SUPP03 43ab8a21 section 2: "S5 若明显变慢，先停你自己
# 这一份再报").  Sent by the PC waiter only after a look printed SLOW_CONFIRMED, with ssh_log.py --allow-term-own.  As the
# stop step of run_t1s6.template.sh: this chain's own shell and worker, matched by user, program and own root path,
# get TERM; nothing else is signalled, nothing is deleted, no S5 or MTR file or process is touched.
set -u
R5=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r06
date '+STOP_LOOK %F %T %z'
CH=$(ps -eo pid,user,args | awk -v a="bash $R5/launch/chain.sh" '$2=="thsxw" && $3=="bash" && index($0,a)>0 {print $1}')
WK=$(ps -eo pid,user,args | awk -v a="$R5/t1/t1_run.py" '$2=="thsxw" && $3 ~ /python$/ && index($0,a)>0 {print $1}')
OU=$(ps -eo pid,user,args | awk -v a="$R5/t1/t1_outer.py" '$2=="thsxw" && $3 ~ /python$/ && index($0,a)>0 {print $1}')
echo "OWN chain=[$CH] outer=[$OU] worker=[$WK]"
for p in $CH $OU $WK; do kill -TERM "$p"; sleep 3; done
sleep 30
echo "S5_SLOWER_OWN_RUN_STOPPED $(date '+%F %T')"
if [ -s "$R5/admin/exit.json" ]; then echo "EXIT $(cat "$R5/admin/exit.json")"; else echo "EXIT none"; fi
ps -eo pid,args | grep -F "$R5/" | grep -v grep
date '+DATE %F %T %z'
