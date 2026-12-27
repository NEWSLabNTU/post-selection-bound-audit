# CL1175 section 4 and CL1179 item 1 on 243, CPU only: waits for the JOB_END line of the repeat job, then compares seed 07 with 243's formal 07 ledger and writes the per-window differences of all three seeds. tmux cl1179_after.
# Reads no label, uses no card, deletes nothing; writes only under cl1167_ndpnet_repeat243/after. Wait cap 2026-12-14 22:00.
set -u
J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; Q=$J/after; A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; PY=$A/venv/bin/python; N=$A/native_v1
F6=$A/ledger_ndpnet_20261006; F7=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007; F8=${A}_s08_20261211/ledger_ndpnet_20261008
export TMPDIR=$J/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
log() { echo "$(date -Is) $*"; }
log "AFTER_WAIT"; (cd "$Q" && sha256sum -c --quiet SUMS) || { log "AFTER_END code differs"; exit 2; }
until grep -q ' JOB_END ' "$J/job.log"; do [ "$(date +%s)" -ge "$(date -d '2026-12-14T22:00:00+08:00' +%s)" ] && { log "AFTER_END wait cap"; exit 3; }; sleep 30; done
log "AFTER_START $(grep ' JOB_END ' "$J/job.log" | tail -1)"; R=0
[ "$(sha256sum < $F7/receipt.json | cut -c1-64)" = 2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96 ] && [ "$(stat -c %s $F7/predictions.sqlite)" = 28961202176 ] || { log "AFTER_END 07 receipt or size differs"; exit 4; }
for p in 1 2; do
  nice -n 10 "$PY" -B "$J/code/compare_formal.py" 20261007 $F7 "$J/runs/a_20261007_p${p}_t1" "$N/windows.jsonl" "$J/code/expected.json" "$Q/formal_20261007_p$p.json"; rc=$?; log "FORMAL_EXIT 20261007 p$p $rc"; [ $rc = 0 ] || R=$rc
done
for s in 6 7 8; do eval "f=\$F$s"
  for p in 1 2; do nice -n 10 "$PY" -B "$Q/per_window.py" "$f" "$J/runs/a_2026100${s}_p${p}_t1" "$N/windows.jsonl" "$Q/formal_2026100${s}_p$p.jsonl"; rc=$?; log "PER_WINDOW_EXIT 2026100$s p$p $rc"; [ $rc = 0 ] || R=$rc; done
done
sha256sum "$Q"/*.json*; log "AFTER_END rc=$R"
