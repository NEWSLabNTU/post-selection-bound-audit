set -u
# CL1017-14 read-only survey on 139 before the seed-07 noise: card, free space, NAS path, the seed-07 runtime layout
# (names only), certificate progress and processes. No writes, no launches, no signals.
date -Iseconds; hostname
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read -r g p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "APP $g,$p,$m,$o"; done
R=/var/tmp/thsxw_mtr_womd07_139_20261210
df -B1 --output=target,avail,size "$R" | tail -n 1 | sed 's/^/DF_VARTMP /'
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
[ -d "$N" ] && echo "NAS_DIR_PRESENT $N" || echo "NAS_DIR_ABSENT $N"
df -B1 --output=avail "$N" 2>/dev/null | tail -n 1 | sed 's/^/DF_NAS_AVAIL /'
ls -d "$N"/s07_* "$N"/20261007 2>&1 | head
echo "== R top"; ls -la --time-style=+%m-%d_%H:%M "$R" | cut -c1-160
for f in $(find "$R" -maxdepth 1 -name '*.log'); do echo "== $f"; grep -E '^(LEDGER_STAGE|READBACK|LEDGER_PROGRESS certificate)' "$f" | tail -4 | cut -c1-200; done
echo "== procs"; ps -u thsxw -o pid=,etime=,args= | grep -E 'production_s07|run_s07|noise_driver|zero_n2' | grep -v grep | cut -c1-200
echo "== other dirs of this line in /var/tmp"; ls -d /var/tmp/thsxw_mtr_* 2>/dev/null
echo CL1017_14_139_SURVEY_END
