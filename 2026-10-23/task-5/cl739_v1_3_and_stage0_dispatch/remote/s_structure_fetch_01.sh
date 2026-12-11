nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 06: read-only.  Print the two csv headers; stop (no fetch) unless both equal the label-free headers
# observed in #3104.  Then print SHA-256 of the four files and a gzip tar of them as base64.
R=/home/thsxw/cl131/planted_signal_cl739
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
date -Iseconds
H1=$(head -1 $F/eval_windows.csv); H2=$(head -1 $F/windows_index.csv)
echo "eval_windows.csv header: $H1"
echo "windows_index.csv header: $H2"
[ "$H1" = "window_id,vehicle_day,recording_id,city_stratum,fold,N_w,L_w,replaceable,widx,ego_speed_t0_mps" ] || { echo "STOP: eval_windows header differs"; exit 5; }
[ "$H2" = "widx,window_id,vehicle_day,recording_id,N_w,L_w,row_offset,n_rows,cand_offset" ] || { echo "STOP: windows_index header differs"; exit 5; }
echo "--- sha256"
cd / && sha256sum ${R#/}/inputs/object_ids_cache.json ${F#/}/eval_windows.csv ${F#/}/windows_index.csv ${F#/}/MANIFEST.json
echo "--- base64 tar.gz"
tar -cf - ${R#/}/inputs/object_ids_cache.json ${F#/}/eval_windows.csv ${F#/}/windows_index.csv ${F#/}/MANIFEST.json | gzip -n | base64 -w0; echo
date -Iseconds
echo === end
