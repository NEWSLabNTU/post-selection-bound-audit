R=/home/thsxw/cl436_womd_reader; S=$R/s07
date -Ins; ls $S | tr '\n' ' '; echo
if [ ! -e $S/pre_20261006 ] && [ ! -e $S/run_20261006.started ]; then echo "skipped: supplement 08 runs only 20261007" > $S/pre_20261006; echo "20261006 step neutralised"; else echo "20261006 already present: $(ls -ld $S/pre_20261006 $S/run_20261006.started 2>&1 | tr '\n' ' ')"; fi
echo "07 started=$(cat $S/run_20261007.started 2>/dev/null) rc=$(cat $S/run_20261007.rc 2>/dev/null)"; cat $S/pre_20261007/S07_PRECHECK.json 2>/dev/null
