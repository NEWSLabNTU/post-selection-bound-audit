nvidia-smi -L
set -euo pipefail
date -Ins
umask 077
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
for phase in trial full; do
    for category in pid exit; do
        path="${phase}_run01.${category}"
        if test -f "$path"; then printf 'SUPP09_RUN %s %s ' "$phase" "$category"; cat "$path"; fi
    done
    path="${phase}_run01.log"
    if test -f "$path"; then printf 'SUPP09_LOG_TAIL %s\n' "$phase"; tail -n 12 "$path"; fi
done
if test -f verified.jsonl; then printf 'SUPP09_FILE_RECEIPTS '; wc -l < verified.jsonl; fi
ps -u "$UID" -o pid=,ppid=,ni=,stat=,etime=,args= | awk '/womd_owner_mount_241[.]py/ && !/awk/'
findmnt -rn -M /home/thsxw/labdrive_home -o SOURCE,FSTYPE,TARGET,MAJ:MIN || true
date -Ins
