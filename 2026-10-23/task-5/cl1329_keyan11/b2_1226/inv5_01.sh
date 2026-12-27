# Batch 2 item 5 (design page 7d8f538e section 9 step 1, research 11, 2026-12-26): read-only listing of the four WOMD
# first-read roots on 241 (NDPNet T1, DenseTNT T1, AutoBot formal_dev35_evo20, Wayformer WF-MAIN-CL1313-a01).
# Prints names, types, sizes and modification times to depth 3; SHA-256 of files up to 64 MiB except under any
# restricted/ folder; never prints content.  journal/ and reader-journal/ are not entered here (names of the folders
# only).  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
lst() {
  R=$1
  echo "== ROOT $R"
  if [ ! -d "$R" ]; then echo "ABSENT $R"; return; fi
  find "$R" -maxdepth 3 \( -name journal -o -name reader-journal \) -prune -printf 'PRUNED %y %p\n' -o -printf '%y %s %TY-%Tm-%Td_%TH:%TM:%TS %p\n' 2>/dev/null | sort -k4 | head -400 | while read -r t s m p; do
    if [ "$t" = "f" ] && [ "$s" -le 67108864 ] && ! echo "$p" | grep -q '/restricted/'; then
      echo "$t $s ${m%.*} $(sha256sum "$p" | awk '{print substr($1,1,16)}') $p"
    else
      echo "$t $s ${m%.*} - $p"
    fi
  done
  echo "COUNT_DEPTH3 $(find "$R" -maxdepth 3 \( -name journal -o -name reader-journal \) -prune -o -print 2>/dev/null | wc -l)"
}
lst /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
lst /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
lst /home/thsxw/cl436_womd_reader/formal_dev35_evo20
lst /home/thsxw/WF-MAIN-CL1313-a01
echo "DATE $(date '+%F %T %z')"
