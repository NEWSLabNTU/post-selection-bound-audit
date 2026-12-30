"""v4 C, 29I P06. Own session plus exact source status receipt line ranges only."""
import hashlib,json,mmap,re,sys
from pathlib import Path
W=Path(__file__).resolve().parent
src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
manual=[
 [
  "\u524d\u63d0 0 C13",
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt"
 ],
 [
  "\u524d\u63d0 0 C27",
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv"
 ],
 [
  "\u524d\u63d0 0 C1800",
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md"
 ],
 [
  "\u524d\u63d0 0 C4038",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json"
 ],
 [
  "\u524d\u63d0 0/3 C4063",
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json"
 ],
 [
  "\u524d\u63d0 0 C4200",
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json"
 ],
 [
  "\u524d\u63d0 0 C4222",
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md"
 ],
 [
  "\u524d\u63d0 0 C4310",
  "cl_mainline_coord_resume_20261226/takeover/NEXT_PRIMARY_29I.md"
 ],
 [
  "\u524d\u63d0 3 C4416",
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh"
 ],
 [
  "\u524d\u63d0 3 C4437",
  "cl_mainline_coord_resume_20261226/takeover/bind_admin29i.py"
 ],
 [
  "\u524d\u63d0 3 C4438",
  "cl_mainline_coord_resume_20261226/takeover/records/bind_admin29i.txt"
 ],
 [
  "\u524d\u63d0 0/3 C4460",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md"
 ],
 [
  "\u524d\u63d0 0/3 C4461",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt"
 ],
 [
  "\u524d\u63d0 0/3 C4476",
  "cl_mainline_coord_resume_20261226/takeover/accept_late29i.py"
 ],
 [
  "\u524d\u63d0 0/3 C4477",
  "cl_mainline_coord_resume_20261226/takeover/records/accept_late29i.txt"
 ],
 [
  "\u524d\u63d0 3 C4494",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C4607",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py"
 ],
 [
  "\u524d\u63d0 0/1 C5700",
  "cl_mainline_coord_resume_20261226/takeover/NEXT_RUNTIME_PRIMARY_29I.md"
 ],
 [
  "\u524d\u63d0 0/1 C5701",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt"
 ],
 [
  "\u524d\u63d0 0/1 C5703",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/step0_outer.py"
 ],
 [
  "\u524d\u63d0 0/1 C5704",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/step0_outer.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C5705",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/P06_OUTER_29I.sh"
 ],
 [
  "\u524d\u63d0 0/1/2 C5706",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/receive_outer.py"
 ],
 [
  "\u524d\u63d0 1/2/3 C3201",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py"
 ],
 [
  "\u524d\u63d0 1 C5707",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/accept_outer.py"
 ],
 [
  "\u524d\u63d0 3 C5059",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_i.txt"
 ],
 [
  "\u524d\u63d0 3 C5046",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py"
 ],
 [
  "\u524d\u63d0 3 C3323",
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json"
 ],
 [
  "\u524d\u63d0 3 C4406",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json"
 ],
 [
  "\u524d\u63d0 3 C5320",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py"
 ],
 [
  "\u524d\u63d0 3 C5302",
  "cl_mainline_coord_resume_20261226/takeover/records/software_primary29i.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C3895",
  "cl131_post_seed2_tools/phase_b/ssh_log.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C5800",
  "cl_mainline_coord_resume_20261226/takeover/P06_OUTER_ORDER_29I.md"
 ],
 [
  "\u524d\u63d0 0/1/2 C5801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_OUTER_ORDER_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C5802",
  "cl_mainline_coord_resume_20261226/takeover/static_outer_29i.py"
 ],
 [
  "\u524d\u63d0 1 C5803",
  "cl_mainline_coord_resume_20261226/takeover/records/static_outer_29i.txt"
 ],
 [
  "\u524d\u63d0 1 C5708",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/PLAN_OUTER_29I.md"
 ],
 [
  "\u524d\u63d0 1 C5709",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_PLAN_OUTER_29I.txt"
 ],
 [
  "\u524d\u63d0 1 C5710",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/accept_outer.txt"
 ],
 [
  "\u524d\u63d0 0/2 C4201",
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 0/3 C4506",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md"
 ],
 [
  "\u524d\u63d0 0/3 C5715",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt"
 ],
 [
  "\u524d\u63d0 0/2 C5804",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/step0_order_outer.py"
 ],
 [
  "\u524d\u63d0 0/2 C5805",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/step0_order_outer.txt"
 ],
 [
  "\u524d\u63d0 0/1/2 C5806",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/preflight_outer.py"
 ],
 [
  "\u524d\u63d0 0/1/2 C5807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/preflight_outer.txt"
 ],
 [
  "\u524d\u63d0 2 C5808",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/check_outer.py"
 ],
 [
  "\u524d\u63d0 2 C5809",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt"
 ],
 [
  "\u524d\u63d0 2 C5810",
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/request.txt"
 ],
 [
  "\u524d\u63d0 2 C5811",
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stdout.txt"
 ],
 [
  "\u524d\u63d0 2 C5812",
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/stderr.txt"
 ],
 [
  "\u524d\u63d0 2 C5813",
  "cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241/meta.json"
 ],
 [
  "\u524d\u63d0 2 C5814",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/return_outer.txt"
 ],
 [
  "\u524d\u63d0 0/1 C5711",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/BOUNDARY.txt"
 ],
 [
  "\u524d\u63d0 4 C5526",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_dirs.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4230",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4231",
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4245",
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4246",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4360",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4362",
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4402",
  "cl_mainline_coord_resume_20261226/takeover/P06_DIR_PREP_29I.md"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4403",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DIR_PREP_29I.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4411",
  "cl_mainline_coord_resume_20261226/takeover/records/verify71_72.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4430",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4431",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_29I.md"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4432",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_29I.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4441",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/PLAN_DIRS_29I.md"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4442",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_PLAN_DIRS_29I.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4443",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/accept_dirs.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4444",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/accept_dirs.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4445",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/first_caller_dirs.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4446",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/diagnose_caller_dirs.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4606",
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4807",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4810",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/request_h_r2.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5500",
  "cl_mainline_coord_resume_20261226/takeover/P06_CREATE_AND_MEASURE_29I_r3.md"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5501",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5502",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_make.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5503",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_make.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5504",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/request.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5505",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stdout.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5506",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/stderr.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5507",
  "cl131_post_seed2_tools/phase_b/ssh_log/12773_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5508",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_make.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5509",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/check_make.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5510",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5511",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/request.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5512",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5513",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stderr.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5514",
  "cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/meta.json"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5515",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/return_measure.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4811",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/parse_h.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4816",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/DELTA_AND_PORTS_P06_29H.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5516",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/check_measure.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5517",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_measure.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5520",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/diagnose_caller_dirs.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5521",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CALLER_DIRS_DIFF.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5522",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/caller_dirs_r2.mjs"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5523",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/step0_dirs.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5524",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/step0_dirs.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5313",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5315",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/scan_c.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4294",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/records/dep.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4800",
  "cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4801",
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5321",
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C4293",
  "cl_mainline_coord_resume_20261226/takeover/dep29i/dep.py"
 ],
 [
  "\u80cc\u666f\u3000\u524d\u4ef6\u4ea4\u63a5\u6587\u8bc1\u91cd\u53e0 C5525",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/scan_dirs.py"
 ],
 [
  "\u5de5\u5177\u3000\u626b\u63cf\u548c\u672c\u673a\u4ea4\u4ed8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/scan_outer.py"
 ],
 [
  "\u5de5\u5177\u3000\u626b\u63cf\u548c\u672c\u673a\u4ea4\u4ed8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/scan_outer.txt"
 ],
 [
  "\u5de5\u5177\u3000\u626b\u63cf\u548c\u672c\u673a\u4ea4\u4ed8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md"
 ],
 [
  "\u5de5\u5177\u3000\u626b\u63cf\u548c\u672c\u673a\u4ea4\u4ed8",
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt"
 ],
 [
  "\u5de5\u5177\u3000\u6587\u8bc1",
  "cl958_reviewer_tools_v6/r3/gate_all.py"
 ],
 [
  "\u5de5\u5177\u3000\u5305\u88c5\u5668\u8ffd\u52a0\uff0c\u672a\u8bfb",
  "cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl"
 ]
]
risk=re.compile(r'''(?i)(?:^|[\s"';&|])((?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b)|\.(unlink|rmdir|remove|rename|kill|send_signal|rmtree)\s*\(|\*\*\* (Delete|Update) File:''')
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/scan_outer.txt').open('x',encoding='utf-8') as fo,src.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as m:
    def log(*x):print(*x,file=fo,flush=True)
    def pin():
        me=sha(Path(__file__).read_bytes())
        log('self observed',me,'expected',sys.argv[1])
        if me!=sys.argv[1]:raise SystemExit('scanner')
    pin()
    start=m.find(b'NEXT_RUNTIME_PRIMARY_29I.md')
    log('source',src,'from NEXT_RUNTIME_PRIMARY_29I.md',start,'to snapshot length',len(m))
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
    for label,command,directory in [["C4516","python -B cl131_post_seed2_tools\\phase_b\\ssh_log.py 10.4.42.241 --script cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\outer_29i\\P06_OUTER_29I.sh --timeout 90","cl131_post_seed2_tools/phase_b/ssh_log/12775_10.4.42.241"]]:
        log("T5 PC actual command",label,command)
        where=W.parents[4]/directory
        for name in ("request.txt","stdout.txt","stderr.txt","meta.json"):
            buf=(where/name).read_bytes()
            total=len(buf.splitlines())
            log("receipt", directory+"/"+name,'lines',("1-"+str(total)) if total else "empty",'sha256',sha(buf))
            if name=="meta.json":
                rec=json.loads(buf)
                log('observed',rec['n'],rec['start'],rec['end'],'rc',rec['rc'])
    log('Manual: one P06 241 foreground call after the separate P06_OUTER_ORDER_29I. No other station actions. Static software only, two roots, no directory listing, no business module import or service.')
    log('PC python -IB -X utf8 SCRIPT SELF_SHA: step0_outer, accept_outer with plan and receipt SHA, step0_order_outer, preflight_outer, check_outer, scan_outer. No repeated acceptance or site invocation.')
    log('Get-Content and Get-FileHash for specific local files. apply_patch adds. gate_all.py covers both plan and handoff. Earlier directory and measurement handoff overlaps this scope, prior scan and order files listed as background.')
    log('The original log wrapper writes local request, stdout, stderr and metadata, appends index. Name-only count for reservations. Older numbered metadata only where bound. No additional live readings.')
    log('Dynamic JS helpers, calls inside the pinned tools, and later readback, drafting, gate and receipt hashes are manually accounted for. No deletion or direct file replacement. No shared log contents.')
    pin()
print('P06 local 29I outer audit')
