# Read-only idle-core check on 241 for the NDPNet T1 early-seal chain r06 (research 11, 2026-12-24).  Writes, starts and stops
# nothing.  The same S5, MTR and core rule as run_t1s6.template.sh (steps others and cpu), printed only.
set -u
S5=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
cpulist() { echo "$1" | tr ',' '\n' | awk -F- 'NF==2{for(i=$1;i<=$2;i++)print i} NF==1&&$1!=""{print $1}'; }
echo "LOOK $(date '+%F %T %z') LOAD $(cat /proc/loadavg)"
echo "STEP others"
for p in $(pgrep -f "$S5/code/entry5.py"); do echo "S5 pid=$p core=$(awk '{print $39}' /proc/$p/stat) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status)"; done
MTRP=""
for p in $(pgrep -f 'mtr_womd|receive241|cl1341|cl829_mtr'); do
  c=$(cat /proc/$p/comm 2>/dev/null)
  case "$c" in tmux*|bash|sh|sleep|tee|"") continue;; esac
  MTRP="$MTRP $p"
  echo "MTR pid=$p comm=$c core=$(awk '{print $39}' /proc/$p/stat) allowed=$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status) args=$(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-160)"
done
MTRNOW="$(for p in $MTRP; do awk '{print $39}' /proc/$p/stat 2>/dev/null; done | sort -nu | paste -sd' ')"
MTRALLOW="$(for p in $MTRP; do cpulist "$(awk '/Cpus_allowed_list/{print $2}' /proc/$p/status 2>/dev/null)"; done | sort -nu | paste -sd' ')"
echo "MTR_NOW [$MTRNOW] MTR_ALLOWED [$MTRALLOW]"
ps -eo pid,user,psr,ni,pcpu,etime,comm --sort=-pcpu | head -12
echo "STEP cpu"
SA="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
sleep 5
SB="$(grep '^cpu[0-9]' /proc/stat | awk '{print $1, $5+$6, $2+$3+$4+$5+$6+$7+$8+$9}')"
IDLE="$(paste -d' ' <(echo "$SA") <(echo "$SB") | awk '{d=$6-$3; i=$5-$2; if (d>0) printf "%s %.3f\n", substr($1,4), i/d}')"
echo "$IDLE" | awk '{printf "IDLE %s %s\n", $1, $2}'
FREE="$(echo "$IDLE" | awk -v now=" $MTRNOW " -v allow=" $MTRALLOW " '{ if ($1!="0" && $1!="1" && $1!="3" && $2 >= 0.80 && index(now, " "$1" ")==0) print (index(allow, " "$1" ") ? 1 : 0), $2, $1 }' | sort -k1,1n -k2,2nr -k3,3n | awk '{print $3}')"
NFREE=$(echo "$FREE" | grep -c .)
echo "IDLE_CORES_USABLE $NFREE ORDER $(echo "$FREE" | paste -sd' ')"
