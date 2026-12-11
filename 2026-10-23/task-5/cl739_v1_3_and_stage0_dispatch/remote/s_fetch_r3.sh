nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 07: read-only.  r2 vs r3 identity-run comparison; access times of the new files; fetch summaries.
R=/home/thsxw/cl131/planted_signal_cl739
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds
echo "--- stat of the new files (before anything here reads them)"
for g in F1_d00_G_direct_main_k00 F1_d00_P_del_del_k00; do T=$(cat $R/runs/chain_r3/groups/$g/STATUS.json | sed -n 's/.*"final_try": "\([^"]*\)".*/\1/p'); echo "$g final_try=$T"; stat -c '%n atime=%x mtime=%y' $R/runs/chain_r3/groups/$g/$T/out/supp07_readings.json; done
mount | grep " /home " | cut -c1-200
echo "--- compare r2 vs r3"
for p in "s07_r2_G F1_d00_G_direct_main_k00" "s07_r2_P F1_d00_P_del_del_k00"; do set -- $p; T=$(sed -n 's/.*"final_try": "\([^"]*\)".*/\1/p' $R/runs/chain_r3/groups/$2/STATUS.json); echo "$1 vs $2/$T"; echo 'IiIiQ0w3Mzkgc3VwcGxlbWVudCAwNyBjaGVjazogcjIgdnMgcjMgaWRlbnRpdHktcnVuIG91dHB1dCB0cmVlcy4gIEV2ZXJ5IGZpbGUgb2YgcjIgZXhjZXB0IE1BTklGRVNULmpzb24gbXVzdCBiZQpieXRlLWlkZW50aWNhbCBpbiByMzsgcjMgbWF5IGFkZCBleGFjdGx5IHN1cHAwN19yZWFkaW5ncy5qc29uOyByMyBNQU5JRkVTVCBtaW51cyB0aGF0IGtleSBtdXN0IGVxdWFsIHIyIE1BTklGRVNULgp1c2FnZTogcHl0aG9uIC1JIC1CIGNvbXBhcmVfcjJfcjNfb3V0cHV0cy5weSBSMl9PVVQgUjNfT1VUIiIiCmltcG9ydCBqc29uLCBvcywgc3lzCmEsIGIgPSBzeXMuYXJndlsxXSwgc3lzLmFyZ3ZbMl0KZGVmIGZpbGVzKHIpOgogICAgb3V0ID0gW10KICAgIGZvciBiYXNlLCBfLCBmcyBpbiBvcy53YWxrKHIpOgogICAgICAgIGZvciBmIGluIGZzOgogICAgICAgICAgICBvdXQuYXBwZW5kKG9zLnBhdGgucmVscGF0aChvcy5wYXRoLmpvaW4oYmFzZSwgZiksIHIpLnJlcGxhY2Uob3Muc2VwLCAnLycpKQogICAgcmV0dXJuIHNvcnRlZChvdXQpCmZhLCBmYiA9IGZpbGVzKGEpLCBmaWxlcyhiKQpleHRyYSA9IHNvcnRlZChzZXQoZmIpIC0gc2V0KGZhKSk7IG1pc3NpbmcgPSBzb3J0ZWQoc2V0KGZhKSAtIHNldChmYikpCmRpZmYgPSBbZiBmb3IgZiBpbiBmYSBpZiBmIGluIGZiIGFuZCBmICE9ICdNQU5JRkVTVC5qc29uJyBhbmQgb3Blbihvcy5wYXRoLmpvaW4oYSwgZiksICdyYicpLnJlYWQoKSAhPSBvcGVuKG9zLnBhdGguam9pbihiLCBmKSwgJ3JiJykucmVhZCgpXQptYSA9IGpzb24ubG9hZChvcGVuKG9zLnBhdGguam9pbihhLCAnTUFOSUZFU1QuanNvbicpKSk7IG1iID0ganNvbi5sb2FkKG9wZW4ob3MucGF0aC5qb2luKGIsICdNQU5JRkVTVC5qc29uJykpKQptYjIgPSB7azogdiBmb3IgaywgdiBpbiBtYi5pdGVtcygpIGlmIGsgIT0gJ3N1cHAwN19yZWFkaW5ncy5qc29uJ30KcHJpbnQoJ3IyX2ZpbGVzPSVkIHIzX2ZpbGVzPSVkIGNvbXBhcmVkPSVkIGRpZmZlcmluZz0lcyBtaXNzaW5nX2luX3IzPSVzIGV4dHJhX2luX3IzPSVzIG1hbmlmZXN0X21pbnVzX25ld19lcXVhbD0lcycKICAgICAgJSAobGVuKGZhKSwgbGVuKGZiKSwgbGVuKFtmIGZvciBmIGluIGZhIGlmIGYgaW4gZmIgYW5kIGYgIT0gJ01BTklGRVNULmpzb24nXSksIGRpZmYsIG1pc3NpbmcsIGV4dHJhLCBtYjIgPT0gbWEpKQpwcmludCgnUkVTVUxUPSVzJyAlICgnU0FNRScgaWYgbm90IGRpZmYgYW5kIG5vdCBtaXNzaW5nIGFuZCBleHRyYSA9PSBbJ3N1cHAwN19yZWFkaW5ncy5qc29uJ10gYW5kIG1iMiA9PSBtYSBlbHNlICdESUZGJykpCg==' | base64 -d | $PY -I -B - $R/runs/$1 $R/runs/chain_r3/groups/$2/$T/out; done
cd $R
L=$(find runs/chain_r3/driver runs/chain_r3/stage0 runs/chain_r3/readout runs/chain_r3/identity_check.json runs/chain_r3/groups runs/s07_r2_G runs/s07_r2_P runs/s07_r3_persist_G runs/s07_r3_persist_P runs/s07_r3_cF_G runs/s07_r3_cF_P logs/run_r3.status logs/tests_supp07.log logs/s07_* logs/table_* logs/driver_r3.* labels/syn_persist/HEADER.json labels/syn_cF/HEADER.json -type f \( -name '*.json' -o -name '*.log' -o -name '*.txt' -o -name '*.time' -o -name '*.stdout' -o -name '*.stderr' -o -name '*.status' -o -name '*.out' -o -name '*.csv' \) 2>/dev/null | grep -v '/actions/' | grep -v 'fits.jsonl' | grep -v 'overlap_pairs' | sort)
echo "--- sha256"
sha256sum $L
echo "--- base64 tar.gz"
tar -cf - $L | gzip -n | base64 -w0; echo
date -Iseconds
echo === end
