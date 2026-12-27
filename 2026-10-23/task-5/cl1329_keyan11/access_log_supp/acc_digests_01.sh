# SHA-256 of the Wayformer and DenseTNT WOMD first-read access-record files on 241 (research 11, 2026-12-24; SUPP03
# 43ab8a21 section 3: "只取摘要，不打开内容").  Read-only: prints, per file, its digest, size, modification time and path;
# never prints content.  The files are the ones the 12-23 补记 of WOMD_EVAL_TRUTH_ACCESS_LOG.md names (14a2f523...):
# Wayformer: prelog, transaction, commit, wait and exit .json in each seed folder of WF-MAIN-CL1313-a01, and the round's
# internal.json; DenseTNT: the reader-journal folder of DenseTNT_CL1330_T1 (reserve-<seed>, closed-<seed>, their .done
# folders, complete), one level and the .done folders' own entries.  The admission journal journal/ is not taken.
set -u
date '+DIGESTS %F %T %z'
one() { if [ -f "$1" ]; then echo "SHA $(sha256sum "$1" | awk '{print $1}') $(stat -c '%s %y' "$1") $1"; elif [ -e "$1" ]; then echo "NOTFILE $1"; else echo "ABSENT $1"; fi; }
W=/home/thsxw/WF-MAIN-CL1313-a01
for s in 06 07 08; do
  for f in prelog transaction commit wait exit; do one "$W/WF-MAIN-CL1313-$s-a01/$f.json"; done
done
one "$W/internal.json"
J=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal
if [ -d "$J" ]; then
  echo "DT_ENTRIES $(ls -A "$J" | wc -l)"
  for e in $(ls -A "$J" | sort); do
    if [ -d "$J/$e" ]; then
      echo "DIR $(stat -c '%y' "$J/$e") $J/$e entries=$(ls -A "$J/$e" | wc -l)"
      for f in $(ls -A "$J/$e" | sort); do one "$J/$e/$f"; done
    else
      one "$J/$e"
    fi
  done
else
  echo "ABSENT $J"
fi
date '+DATE %F %T %z'
