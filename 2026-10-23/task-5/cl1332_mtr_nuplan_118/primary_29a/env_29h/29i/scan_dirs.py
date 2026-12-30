"""v4 C, 29I P06. Own session plus exact directory and disk receipt line ranges only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0/2 C4455",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CREATE_AND_MEASURE_29I_r2.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4448",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CREATE_AND_MEASURE_29I.txt"
 ],
 [
  "\u524d\u63d0 0/2 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0/2 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0/2 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0/2 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 0/2 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0/2 C4200",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json"
 ],
 [
  "\u524d\u63d0 0/2 C4201",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 3 C4230",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh"
 ],
 [
  "\u524d\u63d0 3 C4231",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u524d\u63d0 3 C4245",
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md"
 ],
 [
  "\u524d\u63d0 3 C4246",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4360",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0/2 C4362",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4364",
  "cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0/2 C4366",
  "cl131_post_seed2_tools/phase_b/ssh_log/12772_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4400",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md"
 ],
 [
  "\u524d\u63d0 0/2 C4401",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in"
 ],
 [
  "\u524d\u63d0 0/2 C4402",
  "cl_mainline_coord_resume_20261226/takeover/P06_DIR_PREP_29I.md"
 ],
 [
  "\u524d\u63d0 0/2 C4403",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DIR_PREP_29I.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4411",
  "cl_mainline_coord_resume_20261226/takeover/records/verify71_72.txt"
 ],
 [
  "\u524d\u63d0 2 C4430",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh"
 ],
 [
  "\u524d\u63d0 0/2 C4431",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md"
 ],
 [
  "\u524d\u63d0 0/2 C4432",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4437",
  "cl_mainline_coord_resume_20261226/takeover/bind_admin29i.py"
 ],
 [
  "\u524d\u63d0 0/2 C4438",
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt"
 ],
 [
  "\u524d\u63d0 1 C4441",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_DIRS_29I.md"
 ],
 [
  "\u524d\u63d0 1 C4442",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_DIRS_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C4443",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/accept_dirs.py"
 ],
 [
  "\u524d\u63d0 1 C4444",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_dirs.txt"
 ],
 [
  "\u524d\u63d0 1 C4445",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/first_caller_dirs.txt"
 ],
 [
  "\u524d\u63d0 1 C4446",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/diagnose_caller_dirs.txt"
 ],
 [
  "\u524d\u63d0 3 C4606",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u524d\u63d0 3 C4807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json"
 ],
 [
  "\u524d\u63d0 3 C4810",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py"
 ],
 [
  "\u524d\u63d0 0/2 C5500",
  "cl_mainline_coord_resume_20261226/takeover/P06_CREATE_AND_MEASURE_29I_r3.md"
 ],
 [
  "\u524d\u63d0 0/2 C5501",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5502",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_make.py"
 ],
 [
  "\u524d\u63d0 0/2 C5503",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_make.txt"
 ],
 [
  "\u524d\u63d0 2 C5504",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 2 C5505",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 2 C5506",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 2 C5507",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 2 C5508",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_make.txt"
 ],
 [
  "\u524d\u63d0 2 C5509",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/check_make.py"
 ],
 [
  "\u524d\u63d0 2 C5510",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt"
 ],
 [
  "\u524d\u63d0 3 C5511",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 3 C5512",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 3 C5513",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 3 C5514",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 3 C5515",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_measure.txt"
 ],
 [
  "\u524d\u63d0 4 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u524d\u63d0 3 C5046",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 3 C4811",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py"
 ],
 [
  "\u524d\u63d0 3 C4816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt"
 ],
 [
  "\u524d\u63d0 3 C5516",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/check_measure.py"
 ],
 [
  "\u524d\u63d0 3 C5517",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_measure.txt"
 ],
 [
  "\u524d\u63d0 4 C5518",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md"
 ],
 [
  "\u524d\u63d0 4 C5519",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C5520",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/diagnose_caller_dirs.py"
 ],
 [
  "\u524d\u63d0 1 C5521",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CALLER_DIRS_DIFF.txt"
 ],
 [
  "\u524d\u63d0 1 C5522",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/caller_dirs_r2.mjs"
 ],
 [
  "\u524d\u63d0 0/2 C5523",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_dirs.py"
 ],
 [
  "\u524d\u63d0 0/2 C5524",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_dirs.txt"
 ],
 [
  "\u524d\u63d0 4 C4063",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 4 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 4 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 4 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 4 C5042",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py"
 ],
 [
  "\u524d\u63d0 0/2 C5313",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5315",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_c.txt"
 ],
 [
  "\u524d\u63d0 4 C4294",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt"
 ],
 [
  "\u524d\u63d0 4 C5302",
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5059",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt"
 ],
 [
  "\u524d\u63d0 4 C4800",
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md"
 ],
 [
  "\u524d\u63d0 4 C4801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5041",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py"
 ],
 [
  "\u524d\u63d0 4 C5321",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u524d\u63d0 0/2 C5060",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh"
 ],
 [
  "\u524d\u63d0 4 C4293",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/dep.py"
 ],
 [
  "\u524d\u63d0 4 C4350",
  "cl_mainline_coord_resume_20261226/takeover/software_primary29i.py"
 ],
 [
  "\u524d\u63d0 4 C5320",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C4301",
  "cl_mainline_coord_resume_20261226/takeover/records/receive29i_a.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C4352",
  "cl_mainline_coord_resume_20261226/takeover/P06_COMPONENTS_29I.md"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C4353",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_COMPONENTS_29I.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5000",
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5001",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5061",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/verify_paths_i.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5062",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_PATHS_29I.md"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5063",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_PATHS_29I.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5064",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/verify_paths_i.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5306",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/request.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5308",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stderr.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5322",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/registered_scores.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5323",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5324",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5325",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/scoring.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5326",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/f3_inputs.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5327",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/storage.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5045",
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5303",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_c.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5304",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_c.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5305",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_paths_i.txt"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5312",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/receive_c.py"
 ],
 [
  "\u80cc\u666f\u3000\u65e7\u7ec4\u4ef6\u4ea4\u63a5\u672c\u673a\u6587\u8bc1\u539f\u4ef6 C5314",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/scan_c.py"
 ],
 [
  "\u5de5\u5177\u3000\u6536\u5c3e\u53ca\u8ba1\u5212\u8f93\u51fa",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/scan_dirs.py"
 ],
 [
  "\u5de5\u5177\u3000\u6536\u5c3e\u53ca\u8ba1\u5212\u8f93\u51fa",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_dirs.txt"
 ],
 [
  "\u5de5\u5177\u3000\u6536\u5c3e\u53ca\u8ba1\u5212\u8f93\u51fa",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md"
 ],
 [
  "\u5de5\u5177\u3000\u6536\u5c3e\u53ca\u8ba1\u5212\u8f93\u51fa",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177\u3000\u539f\u6e20\u9053\u672c\u673a\u8ffd\u52a0\uff0c\u4e0d\u8bfb\u8be5\u6587\u4ef6",
  "cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_dirs.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'P06_DIR_PREP_29I.md')
    log('source',src,'from P06_DIR_PREP_29I.md',start,'to snapshot length',len(m))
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
        if hits:flags.append(pos)
        log('call',pos,a.get('timestamp'),e.get('name'),e.get('call_id'),sha(body.encode()),'lex',hits,'ops',re.findall(r"(?:eval\(load\(['\"]([a-z0-9_]+)['\"]\)\)|tools\.([a-z_]+))",body)[:12])
    log('call count',len(calls),'lexical flags by byte offset',flags)
    log('First basename mention in active response items including source literals, not OS open tracing. Manual role map supplements generated references and dynamically composed paths.')
    for j,(role,path) in enumerate(manual):log(role,path,'mention',seen[j] if seen[j] else 'manual')
    for label,command,directory in [["C4430","python -B cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\P06_DIRS_29I.sh --timeout 90","cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241"],["C4230","python -B cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\P06_DISKS_29I.sh --timeout 90","cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241"]]:
        log("T5 PC actual command",label,command)
        where=W.parents[3]/directory
        for name in ("request.txt","stdout.txt","stderr.txt","meta.json"):
            buf=(where/name).read_bytes()
            total=len(buf.splitlines())
            log("receipt", directory+"/"+name,'lines',("1-"+str(total)) if total else "empty",'sha256',sha(buf))
            if name=="meta.json":
                rec=json.loads(buf)
                log('observed',rec['n'],rec['start'],rec['end'],'rc',rec['rc'])
    log('Manual: only the two foreground calls shown. No other access to hosts. New dirs only as ordered, second call read-only. No business invocation, data, labels or shared log body.')
    log('PC helper bodies and dynamically composed paths are not OS tracing. Local python -IB -X utf8 SCRIPT SELF_SHA: step0_dirs, diagnose_caller_dirs, accept_dirs with plan and receipt hashes, step0_make, check_make, check_measure, scan_dirs.')
    log('apply_patch adds only. Get-Content, Get-FileHash, Get-Date, Get-Location. Bound gate_all covers plan and handoffs. Earlier component handoff spans this snapshot, covered separately in records/scan_c.txt. Hash-only receipts in the order are not new measurements.')
    log('Preserved parser error and corrected display call. Exclusive PC records. Original wrapper writes request.txt with CRLF and appends local index. Only name count and task-specific or explicitly bound receipts. No action on co-owned access log.')
    log('Snapshot omits subsequent readback of this audit, writing and committing its handoff, and hashing that pair. No change of station state by that tail.')
    pin()
print('P06 create and measure v4 session audit')
