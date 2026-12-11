# r3 package found in this delivery root, not produced by this executor session

Observed 2026-12-07 14:02 (PC clock) while preparing the on-demand status read.

- Files created 2026-12-06 17:36:17-18 (+08:00), about two minutes after this session's last turn ended:
  tools/build_package_r3.py, tools/make_launch_tp_r3.py, derived_r3/ (incl. entry_tp.py 8dee3acd..., launch_tp_a1.sh b1838245...),
  deploy_3/ (tree.tar b4d58f98...), rehearsal_3/, records/PACKAGE_3.json. No PRE_RUN_SHA record, no report, no supersedes note.
- Only code change against r2: derived_r3/entry_tp.py line 463 passes 'highest' to make_adapter_formal instead of the formal
  config's float32_matmul_precision ('medium', observed in the 142 dry check, record 2172). The model identity would still
  carry 'medium', so acceptance row T1.4 (three precision readings equal) would fail on an r3 run.
- 142 record 2175 (2026-12-06 17:36:28-31 +08:00, rc 0) deployed tree_3 to /tmp3/thsxw_mtr_formal/throughput06_20261206/tree_3;
  MANIFEST 27 OK. No later 142 record names throughput06, tree_3 or launch_tp: nothing was launched.
- No ruling about matmul precision found in cl858_handoff_wayformer_review_4/schedule_20261206.

Disposition by this session: r3 files and tree_3 are left untouched (not used, not deleted). The approved path stays
PREP_REPORT_TP_NUPLAN_20261206.md (cb94b7ae) with derived_r2/launch_tp_a1.sh (c231dfd2), unless the owner rules otherwise.
