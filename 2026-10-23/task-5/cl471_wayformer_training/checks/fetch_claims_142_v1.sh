# CL471 read-only fetch: per-step timing/events of the DDP test runs, two configs for the generator comparison, rehearsal log.
nvidia-smi -L >/dev/null
cd /tmp3/thsxw_wf || exit 1
tar -cf - ddptest/*/runs/*/timing_rank*.jsonl ddptest/*/runs/*/run_events*.jsonl dry/dry_formal.json cl471/rehearsal_20261122T174843/rehearsal.log cl471/rehearsal_20261122T174843/configs/formal-s20261007-v1.r_now.json | base64 -w0
echo
