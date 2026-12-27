# CL1179 items 1 and 2 on 118: the CPU parts; tmux cl1179_cpu. Uses no card, reads no label, deletes nothing. Writes under cl1148_ctrain/cl1179 and trial_06 only.
set -u
J=/home/thsxw/cl1148_ctrain; Q=$J/cl1179; N=/home/thsxw/ndpnet_womd_prep_20261202; PY=/home/thsxw/cl820/cl823/venv/bin/python; T=$Q/tmp; mkdir -p "$T"; cd "$T"; ROOT=training-00994
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T
log() { echo "$(date -Is) $*"; }
tr_() { env CL1148_SET=$1 PYTHONPATH=$N/deps:$J/code nice -n 19 $PY -B "${@:2}"; }
log "CPU_START"; (cd "$Q" && sha256sum -c --quiet SUMS) || { log "CPU_END code differs"; exit 2; }
tr_ start_01 "$Q/cap_count.py" known; log "KNOWN rc=$?"
tr_ trial_06 $J/code/ego_arrays.py arrays $ROOT 66 | tail -1; tr_ trial_06 $J/diag/code_07/cpu_reference.py $ROOT > "$Q/reference.log" 2>&1 & r=$!
mkdir "$Q/cap"; for k in 0 1 2; do env PYTHONPATH= nice -n 19 $PY -B "$Q/cap_count.py" eval $k 3 "$Q/cap/part_$k.jsonl" > "$Q/cap/part_$k.log" 2>&1 & p[$k]=$!; done
wait $r; log "REFERENCE rc=$? $(grep -c '^PRED' "$Q/reference.log") seeds; $(grep map_encoder "$Q/reference.log")"
for k in 0 1 2; do wait ${p[$k]}; log "CAP part $k rc=$? $(tail -1 "$Q/cap/part_$k.log" | cut -c1-200)"; done
sha256sum "$Q"/cap/*.jsonl /mnt/renegade/thsxw/cl1148_ctrain/trial_06/pred/ndpnet/*/*.npz; log "CPU_END"
