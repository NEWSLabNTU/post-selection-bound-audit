# Read-only: what the recorder of this host has written. r2: also the program digests of every START receipt (the receipts are written without a space after the colon, which reader_r1.sh missed).
P=/mnt/wd/thsxw; [ -d $P/thsxw_mtr_womd_observe_20261213 ] || P=/var/tmp; cd $P/thsxw_mtr_womd_observe_20261213; echo "FETCH $(date -Iseconds) $(hostname)"; tail -n 3 observe.log
for f in $P/thsxw_mtr_womd0[678]_13[39]_curves_20261212/*/seg_*/START_*.json; do [ -e "$f" ] && echo "START_CODE ${f#$P/} $(grep -oE '"noise_(reg|curve|share)\.py": *"[0-9a-f]{64}"' "$f" | tr -d ' "' | tr '\n' ' ')"; done
echo "OBS_ALIVE $(pgrep -u "$(id -un)" -f '^bash observe_r1.sh' | wc -l)"; cat snapshots.log; echo FETCH_END
