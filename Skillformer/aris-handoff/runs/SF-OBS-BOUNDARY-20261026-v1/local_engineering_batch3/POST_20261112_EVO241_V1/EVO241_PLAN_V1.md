# 241 profile v2: read the role stores from the evo copies (2026-11-12)

中文摘要：
- **用户决定：** 原话"改"，即剩下的 run 改读 evo（NVMe）。
- **原因：** qraw1002 在 241 上卡在机械盘：训练进程处在 D 状态，GPU0 空闲，速度约 810–900 步/小时。页缓存预热留不住 D0，已停掉。
- **evo 副本：** 11-10 经用户同意拷贝；11-12 在 241 上重新逐文件核对，4 份清单、5219 个文件、23.8 GB，没有不一致，用时 32 秒（约 750 MB/s）。
- **改动范围：** 241 配置的 3 个代码文件，加 1 个测试修正。common 新增 `evo_roles`，计划校验接受原路径或 evo 路径（两者必须一致）；prepare 生成 evo 计划；remote v16 只放行 evo 下的两个角色目录，且不能含符号链接。
- **测试：** 241 服务器上 evo241 6/6、site241 6/6、sup15_241 5/5、classify_241 24/24、siteiso_241 5/5；本地计划逻辑核对 5 项全部符合预期。
- **顺序：** qraw1002 的 readback 先用现有代码完成（新代码会因代码链 SHA 不同拒绝旧计划，这是预期的）。之后把复审过的派生结果放进 RERUN_V1_241，再用 60 小时窗口建 BATCH_LIVE4。

## Why
qraw1002 (241, GPU0) is disk-bound: training process in D state in 5/5 samples, GPU0 0% in most samples,
~810-900 updates/h vs ~7700/h for qraw1001 on 243. A page-cache warmer (D0, 9.7 GB) did not hold: pass 2 was as slow
as pass 1 (others' reads evict it); it was stopped with warm_stop_v7 (STOPPED_AND_RESCAN_EMPTY).

## Evo copies
/mnt/evo/thsxw/skillformer_obs_boundary_v1_data/a4_roles_{d0,v0}_20261106_v1 (copied 2026-11-10 with the user's
consent "这23GB可以放evo里面，不过我们跑完之后要把他删掉。"). Re-verified on 241 today with
setup/verify_roles241_v1.py (225b3042…) against setup/role_pins241_v1.json (2b008b65…): 4 manifests, 5219 files,
23,847,443,192 bytes, no mismatch, no missing file, 32 s. No symlink in the folder (find -type l: 0); readlink -f of
the D0 root equals the path. Removal duty unchanged (delete after our 241 runs, with the user's confirmation).

## Change (derive_site241_v2.py; DIFF_DERIVE_V1_TO_V2.txt; generated diff DIFF_LIVE_TO_EVO.txt)
1. common v24: `EVO_DATA`, `EVO_ROLE_DIRS`, `evo_roles` (paths inside the two role stores under WORK -> same relative
   path under EVO_DATA; nothing else).
2. common task_config: `evo = payload role_stores == evo_roles(op role_stores)`; role stores must be the original
   (WORK) ones or exactly their evo images; with evo, the expected request is evo_roles(orig_req), so the request's
   four role-manifest paths must be evo too (mixed forms are refused).
3. common v23_policy_roles: the policy role-store record matches in either form.
4. common rebuild_plan (batch member launch): role stores = evo images.
5. prepare: new controls (request) and launch plans use evo images.
6. remote v16: a role root whose grandparent is EVO_DATA must have one of the two store names and resolve() == path;
   all others keep own_root unchanged. path.name in {D0, V0} and plain_directory(inputs/targets/exclusions) unchanged.
7. test only: test_site241_v1 uses c.BUNDLE (the bundle2 rename of this morning left the literal a4_dr_bundle).
Staging RERUN_V1_241E_STAGE equals the live RERUN_V1_241 except these four files (byte comparison).

## Tests
- 241 server (run_server_tests_241e_v1.py, staging upload): e241t1: sup15_241 5/5, classify_241 24/24, siteiso_241 5/5
  (evo241 had a wrong base class, site241 the stale bundle literal); e241t2: evo241 6/6 (a: remote v16 real detached
  launch with the evo roots, LAUNCHED, watchdog NOT_NEEDED, 0 signals; b/c bundle refusals; d wrong store name,
  e swapped roots, f too deep: refused before any task-root write or spawn), site241 6/6.
- Local light check with the staging code (EVO_LOGIC_CHECK below): prepare's plan from LIVE3 STATE1 has evo roots and
  4 evo role-manifest paths in the request (0 /home); validate_plan accepts it; refuses mixed D0 evo + V0 home,
  /home roles + evo request, an evo-like root elsewhere, evo roles + /home request file. LIVE3's qraw1002 plan is
  refused under the new code by the chain SHA (expected: plans pin the chain).

## Sequencing (no change to LIVE3)
1. qraw1002 keeps running under LIVE3 (current code). Before its readback nothing changes in RERUN_V1_241.
2. Readback(s) of qraw1002 with the current code and LIVE3 approval; amended_state -> NEXT_ATTEMPT.
3. Run derive_site241_v2.py into RERUN_V1_241 (output must equal the reviewed staging files byte for byte).
4. BATCH_LIVE4: 60 h window (2026-11-12T04:16Z + 3600 min), evo plans, spec review, user approval reply
   (the v5.3 pre-approval ends 2026-11-12T16:13Z).

## EVO_LOGIC_CHECK (2026-11-12, staging code, local light check)
request: evo role paths 4 | /home role paths 0
PASS evo plan from prepare | accepted
PASS mixed D0 evo + V0 home | refused: role stores and codec-1 producer must be the original batch's
PASS /home roles + evo request | refused: rerun request differs from the original beyond the allowed fields
PASS evo-like root elsewhere | refused: role stores and codec-1 producer must be the original batch's
PASS evo roles + /home request file | refused: rerun request differs from the original beyond the allowed fields
(LIVE3 qraw1002 plan under the new code: refused "A4 action chain SHA differs", expected.)
