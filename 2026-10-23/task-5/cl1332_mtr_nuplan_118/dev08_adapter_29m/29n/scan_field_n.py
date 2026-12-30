"""v4 C, scan_field_n. This session only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C7600",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7601",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt"
 ],
 [
  "\u524d\u63d0 0 C7602",
  "cl1332_mtr_nuplan_118/primary_29n/step0_29n.py"
 ],
 [
  "\u524d\u63d0 0 C7603",
  "cl1332_mtr_nuplan_118/primary_29n/records/step0_29n.txt"
 ],
 [
  "\u524d\u63d0 0 \u5de5\u5177\u548c\u6743\u9650 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0 \u5de5\u5177\u548c\u6743\u9650 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0 \u5de5\u5177\u548c\u6743\u9650 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0 \u5de5\u5177\u548c\u6743\u9650 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0 C4622",
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md"
 ],
 [
  "\u524d\u63d0 1/2 C5190",
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md"
 ],
 [
  "\u524d\u63d0 1/2 C5500",
  "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOY_READ_29L.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5525",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5578",
  "cl_mainline_coord_resume_20261226/takeover/mtr_cache_29m/REPORT_CACHE_29M.md"
 ],
 [
  "\u524d\u63d0 1/2 C5597",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md"
 ],
 [
  "\u524d\u63d0 1/2 C5756",
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_STATUS_29M_r4.md"
 ],
 [
  "\u524d\u63d0 1/2 C5800",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json"
 ],
 [
  "\u524d\u63d0 0 \u5de5\u5177\u548c\u6743\u9650 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 1/2 C7606",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh"
 ],
 [
  "\u524d\u63d0 1/2 C7607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u5de5\u5177 1/2 C7604",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/basis29n.py"
 ],
 [
  "\u524d\u63d0 0 C7605",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/basis29n.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7608",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_first.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7609",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_author.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7610",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_author.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7611",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_fix.diff"
 ],
 [
  "\u5de5\u5177 1/2 C7612",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/input_loc.py"
 ],
 [
  "\u524d\u63d0 1/2 C7613",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/input_loc.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7614",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_original_js.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7615",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/author_local_js_r2.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7616",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh"
 ],
 [
  "\u524d\u63d0 1/2 C5040",
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh"
 ],
 [
  "\u524d\u63d0 1/2 C5043",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 1/2 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 1/2 C3206",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 1/2 C5045",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u524d\u63d0 1/2 C6804",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md"
 ],
 [
  "\u524d\u63d0 1/2 C5180",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md"
 ],
 [
  "\u524d\u63d0 1/2 C5490",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_ORIGIN_29L.md"
 ],
 [
  "\u524d\u63d0 0 C5491",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/CLAIMS_HANDOFF_P06_ORIGIN_29L.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5460",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh"
 ],
 [
  "\u524d\u63d0 1/2 C7620",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in"
 ],
 [
  "\u524d\u63d0 1/2 C7621",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.request.in"
 ],
 [
  "\u524d\u63d0 1/2 C7622",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in"
 ],
 [
  "\u524d\u63d0 1/2 C7623",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.request.in"
 ],
 [
  "\u524d\u63d0 1/2 C4610",
  "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C5554",
  "cl_mainline_coord_resume_20261226/takeover/records/test_placement_29m_r2.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7624",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/sources_29n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7625",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/sources_29n.txt"
 ],
 [
  "\u524d\u63d0 0 C7630",
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7631",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7632",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_capacity.py"
 ],
 [
  "\u524d\u63d0 0 C7633",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_capacity.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5838",
  "cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py"
 ],
 [
  "\u524d\u63d0 1/2 C5839",
  "cl_mainline_coord_resume_20261226/takeover/records/capacity_offline_29n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7634",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_capacity.py"
 ],
 [
  "\u524d\u63d0 1/2 C7635",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_CAPACITY_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7636",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_CAPACITY_29N.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7637",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7638",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity_exit.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7639",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_capacity.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7640",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_capacity.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7641",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/scan_hold29n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7642",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scan_hold29n.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7645",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/HOLD_CAPACITY_29N.md"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7646",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/hold_gate_first.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7650",
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md"
 ],
 [
  "\u524d\u63d0 0 C7651",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7652",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_recovery.py"
 ],
 [
  "\u524d\u63d0 0 C7653",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_recovery.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7654",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/COUNT_REASON_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7655",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py"
 ],
 [
  "\u5de5\u5177 1/2 C7656",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/verify_count_diff.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7657",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_count_diff.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7658",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/count_29n.diff"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7659",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/judge_count_29n.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7660",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit_second_29n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7661",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/source_entry_diag.py"
 ],
 [
  "\u524d\u63d0 1/2 C7662",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/source_entry_diag.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7663",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/scan_entry29n.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7664",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scan_entry29n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7667",
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7668",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_FIXTURE_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7669",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_fixture.py"
 ],
 [
  "\u524d\u63d0 0 C7670",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_fixture.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C5907",
  "cl_mainline_coord_resume_20261226/takeover/diag_29n_capacity_raw.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C5908",
  "cl_mainline_coord_resume_20261226/takeover/records/diag_29n_capacity_raw.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7671",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/MODE_REASON_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7672",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/check_mode_29n.py"
 ],
 [
  "\u5de5\u5177 1/2 C7673",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/mode_delta.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7674",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/mode_delta.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7675",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/fixture_mode.diff"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7676",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/check_mode_29n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7677",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/preflight_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7678",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/preflight_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7679",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/capacity_terminal.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7680",
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7681",
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7682",
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7683",
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/meta.json"
 ],
 [
  "\u5de5\u5177 1/2 C7684",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/verify_actual_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7685",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_actual_n.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7800",
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7802",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_dev_n.py"
 ],
 [
  "\u524d\u63d0 0 C7803",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_dev_n.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5520",
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md"
 ],
 [
  "\u524d\u63d0 1/2 C5909",
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5911",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/GAPS_08.tsv"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5912",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/PLAN_08_29N.md"
 ],
 [
  "\u524d\u63d0 0 C5913",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/CLAIMS_PLAN_08_29N.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5915",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/records/check_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5917",
  "cl_mainline_coord_resume_20261226/takeover/records/accept_admin_primary_29n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7804",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/basis_joint.py"
 ],
 [
  "\u524d\u63d0 0 C7805",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/basis_joint.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7819",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7820",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py"
 ],
 [
  "\u524d\u63d0 0 C7821",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py"
 ],
 [
  "\u524d\u63d0 0 C7824",
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7825",
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7834",
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md"
 ],
 [
  "\u524d\u63d0 1/2 C7835",
  "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REPORT_B01_SCOPE_02.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7836",
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/REPORT_DEV08_PREP.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7837",
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md"
 ],
 [
  "\u524d\u63d0 0 C7841",
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_T01_P01_B01.txt"
 ],
 [
  "\u524d\u63d0 0 C7842",
  "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/CLAIMS_REPORT_B01_SCOPE_02.txt"
 ],
 [
  "\u524d\u63d0 0 C7843",
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/CLAIMS_REPORT_DEV08_PREP.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7807",
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7808",
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7809",
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7810",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/HANDOFF_ADAPTER_29M.md"
 ],
 [
  "\u524d\u63d0 0 C7811",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_HANDOFF_ADAPTER_29M.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7812",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/intake_n.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7829",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7832",
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/HANDOFF_CAUSE_118_28.md"
 ],
 [
  "\u524d\u63d0 0 C7833",
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/CLAIMS_HANDOFF_CAUSE_118_28.txt"
 ],
 [
  "\u524d\u63d0 1/2 C2432",
  "cl1332_mtr_nuplan_118/exec/score_gates/chain_gates.sh"
 ],
 [
  "\u524d\u63d0 1/2 C2457",
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C2458",
  "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C2620",
  "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py"
 ],
 [
  "\u524d\u63d0 1/2 C2449",
  "cl1332_mtr_nuplan_118/exec/score_gates/packing_parallel.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C2749",
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/bound08.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C2754",
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/gate08.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C2755",
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/pack08.py"
 ],
 [
  "\u524d\u63d0 1/2 C7686",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in"
 ],
 [
  "\u524d\u63d0 1/2 C7687",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in"
 ],
 [
  "\u524d\u63d0 1/2 C7688",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in"
 ],
 [
  "\u524d\u63d0 1/2 C7689",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in"
 ],
 [
  "\u524d\u63d0 1/2 C7690",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in"
 ],
 [
  "\u524d\u63d0 1/2 C7691",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.bindings.in"
 ],
 [
  "\u524d\u63d0 1/2 C7692",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in"
 ],
 [
  "\u524d\u63d0 1/2 C7693",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.bindings.in"
 ],
 [
  "\u5de5\u5177 1/2 C7694",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/origins_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7695",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7696",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N.sh"
 ],
 [
  "\u5de5\u5177 1/2 C7852",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_n07.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7854",
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7855",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7856",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/step0_issuer.py"
 ],
 [
  "\u524d\u63d0 0 C7857",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/step0_issuer.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7850",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_SOFTWARE_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7851",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_SOFTWARE_29N.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7853",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_n07.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7858",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit07_versions.txt"
 ],
 [
  "\u524d\u63d0 0 C7862",
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md"
 ],
 [
  "\u524d\u63d0 0 C7863",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_EXTRA_29N_ORDER_r3.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7864",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/extra_zero_n.py"
 ],
 [
  "\u524d\u63d0 0 C7865",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_zero_n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7860",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_edges07.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7861",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_edges07.txt"
 ],
 [
  "\u80cc\u666f \u4ec5\u5f15\u6d3e\u5355\u56de\u6267 \u672a\u6253\u5f00 C4201",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f \u4ec5\u5f15\u6d3e\u5355\u56de\u6267 \u672a\u6253\u5f00 C4756",
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md"
 ],
 [
  "\u524d\u63d0 0 C5806",
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md"
 ],
 [
  "\u524d\u63d0 0 C5840",
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md"
 ],
 [
  "\u524d\u63d0 1/2 C5940",
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 1/2 C5941",
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt"
 ],
 [
  "\u80cc\u666f \u4ec5\u5f15\u6d3e\u5355\u56de\u6267 \u672a\u6253\u5f00 C5952",
  "cl_mainline_coord_resume_20261226/takeover/intake_p06_and_ndp_29n.py"
 ],
 [
  "\u80cc\u666f \u4ec5\u5f15\u6d3e\u5355\u56de\u6267 \u672a\u6253\u5f00 C5953",
  "cl_mainline_coord_resume_20261226/takeover/records/intake_p06_and_ndp_29n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5962",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/WORKSPACE_29N.md"
 ],
 [
  "\u524d\u63d0 0 C5963",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/CLAIMS_WORKSPACE_29N.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C5971",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/P06_EXTRA_REASON_29N.sh"
 ],
 [
  "\u524d\u63d0 1/2 C5972",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/EXTRA_PLAN.md"
 ],
 [
  "\u524d\u63d0 1/2 C5973",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/check_extra.py"
 ],
 [
  "\u524d\u63d0 1/2 C5974",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/records/extra01.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5975",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/records/extra01_status.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5976",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/EXTRA_HANDOFF_29N.md"
 ],
 [
  "\u524d\u63d0 0 C5977",
  "cl_mainline_coord_resume_20261226/takeover/mtr_join3_29m/29n/CLAIMS_EXTRA_HANDOFF_29N.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5980",
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER.md"
 ],
 [
  "\u524d\u63d0 1/2 C5981",
  "cl_mainline_coord_resume_20261226/takeover/records/first_extra_order29n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5984",
  "cl_mainline_coord_resume_20261226/takeover/records/second_extra_order29n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5831",
  "cl_mainline_coord_resume_20261226/takeover/bind131_29n.py"
 ],
 [
  "\u524d\u63d0 1/2 C5832",
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5878",
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5967",
  "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5968",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5927",
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md"
 ],
 [
  "\u5de5\u5177 1/2 C7866",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_extra_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7867",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_extra_n.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7868",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_pre_exit.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7869",
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md"
 ],
 [
  "\u524d\u63d0 0 C7870",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7871",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/origin_zero_n.py"
 ],
 [
  "\u524d\u63d0 0 C7872",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origin_zero_n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7873",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_scope_extra.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7874",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_scope_extra.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5949",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/HANDOFF_DEV08_PC_29N.md"
 ],
 [
  "\u524d\u63d0 0 C5950",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/CLAIMS_HANDOFF_DEV08_PC_29N.txt"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C5978",
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C6011",
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/joint_n/C125_REQUEST.tsv"
 ],
 [
  "\u5de5\u5177 1/2 C7875",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/index_c125_n.py"
 ],
 [
  "\u80cc\u666f 08\u72ec\u7acb\u5206\u652f C7876",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/records/index_c125_n.txt"
 ],
 [
  "\u524d\u63d0 0 C7877",
  "cl_mainline_coord_resume_20261226/takeover/P06_DELTA_ACTIONS_29N_r3.md"
 ],
 [
  "\u524d\u63d0 0 C7878",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7879",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/delta_zero_n.py"
 ],
 [
  "\u524d\u63d0 0 C7880",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/delta_zero_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C5833",
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md"
 ],
 [
  "\u524d\u63d0 0 C5985",
  "cl_mainline_coord_resume_20261226/takeover/P06_EXTRA_29N_ORDER_r3.md"
 ],
 [
  "\u524d\u63d0 0 C5986",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_EXTRA_29N_ORDER_r3.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6021",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N.sh"
 ],
 [
  "\u5de5\u5177 1/2 C6022",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_n07.py"
 ],
 [
  "\u524d\u63d0 1/2 C6023",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_n07.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C6024",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_edges07.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C6025",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit07_versions.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6026",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_SOFTWARE_29N.md"
 ],
 [
  "\u524d\u63d0 0 C6027",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_SOFTWARE_29N.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6028",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C6031",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_extra_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C6032",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_extra_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6033",
  "cl_mainline_coord_resume_20261226/takeover/records/review_extra_and_07.txt"
 ],
 [
  "\u524d\u63d0 0 C6035",
  "cl_mainline_coord_resume_20261226/takeover/records/first_delta_actions.txt"
 ],
 [
  "\u524d\u63d0 0 C6037",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r2.txt"
 ],
 [
  "\u524d\u63d0 1/2 C6038",
  "cl_mainline_coord_resume_20261226/takeover/records/P07_VERSION_29N_r2.sh"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7881",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/DELTA_REASON_N.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7882",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_scope_r2.py"
 ],
 [
  "\u5de5\u5177 1/2 C7883",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/delta_basis_n.py"
 ],
 [
  "\u524d\u63d0 0 C7884",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/delta_basis_n.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7885",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scope_n.diff"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7886",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_scope_r2.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7887",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/extra_terminal.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7888",
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7889",
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7890",
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7891",
  "cl131_post_seed2_tools/phase_b/ssh_log/12828_10.4.42.241/meta.json"
 ],
 [
  "\u5de5\u5177 1/2 C7892",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/revise_member_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7893",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/revise_member_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7894",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N_r2.sh"
 ],
 [
  "\u5de5\u5177 1/2 C7895",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_member_r2.py"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7896",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/P07_VERSION_29N_r2.sh.diff"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7897",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_member_r2.py.diff"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7898",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_member_r2.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7899",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/receipt_extra_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7900",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/receipt_extra_n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7901",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/pre_member_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7902",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/pre_member_n.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7903",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/member_terminal.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7904",
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7905",
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7906",
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 1/2 C7907",
  "cl131_post_seed2_tools/phase_b/ssh_log/12829_10.4.42.241/meta.json"
 ],
 [
  "\u5de5\u5177 1/2 C7908",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/receipt_member_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7909",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/receipt_member_n.txt"
 ],
 [
  "\u5de5\u5177 1/2 C7910",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/budget_primary_n.py"
 ],
 [
  "\u524d\u63d0 1/2 C7911",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/budget_primary_n.txt"
 ],
 [
  "\u80cc\u666f \u9996\u6b21\u4e0e\u4fee\u8ba2\u8bc1\u636e C7665",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/RETURN_ENTRY_29N.md"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177\u3000\u6280\u80fd",
  "C:/Users/12254/.codex/skills/research-core/SKILL.md"
 ],
 [
  "\u5de5\u5177\u3000\u6280\u80fd",
  "C:/Users/12254/.codex/skills/research-analysis/SKILL.md"
 ],
 [
  "\u5de5\u5177\u3000\u672c\u4eba\u4f1a\u8bdd",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl"
 ],
 [
  "\u5de5\u5177 \u626b\u63cf",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/scan_field_n.py"
 ],
 [
  "\u524d\u63d0 3 \u626b\u63cf\u539f\u4ef6",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/scan_field_n.txt"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u4ea4\u63a5",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/HANDOFF_FIELD_29N.md"
 ],
 [
  "\u5de5\u5177 \u9884\u5217\u56de\u6267",
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_HANDOFF_FIELD_29N.txt"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_field_n.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'DISPATCH_PRIMARY_29N.md')
    log('source',src,'from DISPATCH_PRIMARY_29N.md',start,'to snapshot length',len(m))
    log('Only response_item tool inputs, byte offsets, timestamps, call ids, SHA256 of input, lexical flags; no prior task or external sources.')
    if start<0:raise SystemExit('anchor')
    m.seek(m.rfind(b'\n',0,start)+1)
    calls=[]
    flags=[]
    seen=[None]*len(manual)
    while m.tell()<len(m):
        pos=m.tell()
        raw=m.readline()
        if not raw.endswith(b'\n') or b'response_item' not in raw[:200]:continue
        a=json.loads(raw)
        e=a.get('payload',{})
        kind=e.get('type')
        source=raw.decode('utf-8').lower().replace(chr(92),'/').replace('//','/')
        for j,(role,path) in enumerate(manual):
            if not seen[j] and path.rsplit('/',1)[-1].lower() in source:seen[j]=pos
        if kind not in ('function_call','custom_tool_call'):continue
        body=str(e.get('input',e.get('arguments','')))
        calls.append(pos)
        hits=[z.group().strip() for z in risk.finditer(body)]
        if hits:
            flags.append(pos)
            for z in risk.finditer(body):log('literal',pos,repr(body[max(0,z.start()-24):z.end()+29]))
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    log("Manual: Scope includes earlier 29N first refusals and new files. Source order commands C7630, C7862 and C7877 only. Sec 1/2 = field, costs and software. Sec 0 = administrative authority. Tools and non-field material listed as context. No reruns of a live measurement.")
    log("Manual: Three foreground read-only calls through original cl131_post_seed2_tools/phase_b/ssh_log.py, with --timeout 90, host 10.4.42.241. Nothing else sent. All observed 2026-12-29 +08:00. Only the following directories under phase_b/ssh_log are our new calls. Names only for numbering.")
    log("Manual: 12823_10.4.42.241, 13:12:33 to 13:12:35. C7616. request.txt 1-273, stdout.txt 1, stderr.txt empty, meta.json 1-10. C7679 through C7685.")
    log("Manual: 12828_10.4.42.241, 13:25:11 to 13:25:12. C5971. request.txt 1-155, stdout.txt 1, stderr.txt empty, meta.json 1-10. C7887 through C7891 and C7899-C7900.")
    log("Manual: 12829_10.4.42.241, 13:27:04 to 13:27:05. C7894. request.txt 1-169, stdout.txt 1, stderr.txt empty, meta.json 1-10. C7903 through C7909.")
    log("Manual: Manual role map includes delegated aliases, planned documents, dynamically constructed names, references and generated outputs. get time, pinned document gate, Get-Content, Get-FileHash, creation of handoff and adjacent receipt and their hash readback follow snapshot. No shared trial log, no deployment, no research files.")
    pin()
print('local scan.')
