# Round 2 after API_REVIEW_ATTEMPT9 (BLOCK on launch evidence)

中文摘要：
- **阻断项（真实阶段和训练器能否接受、是否真从 evo 读）已回应：**
  - 代码阅读：训练加载器 formal_data_load_v5 只要求清单路径是绝对路径、文件名正确，以清单所在目录为根读取数据，并逐文件校验 SHA。
  - 范围确认：代码包内对角色路径做 WORK 约束的只有 finalizer 的 precheck_role_sources，训练启动不经过它。policy 和 task_spec 里没有角色路径。acceptor 只比较 data_sha256。
  - 241 实测：用代码包里真实的 load_group 从 evo 读取 D0、V0 各一组，SHA 全部一致；进程映射的数据文件在 /mnt/evo 下 2 个，/home 下 0 个。
- **非阻断项已处理：**
  - 派生脚本的错误说明已改正；
  - remote v16 收紧为两种真实的（目录, 角色）组合；
  - evo241 和 sup15_241 在 241 上重跑，6/6、5/5。

## Blocking item: the real stage and trainer accept and read the evo paths
1. **Code reading (bundle files, unchanged).**
   - formal_data_load_v5 (trainer loader):
     - `path = Path(artifact["path"])`;
     - requires `path.is_absolute()` and `path.name == kind + "_manifest.json"`;
     - `read_verified(path, artifact["sha256"])`;
     - returns `path.parent` as the data root;
     - groups are opened as `root / entry["directory"]`.
   - formal_data_store_v5.load_group verifies every file's SHA-256 before use. No WORK or own_root check is applied to these paths.
   - In the bundle, a role path is confined to WORK only in a4_action_remote_v7's `precheck_role_sources` / `source_path`, used by the role-aggregation (finalizer) action, not by task launches.
   - a4_remote_stage_v17r uses `request["data_artifacts"]` only for SHAs (line 197).
   - formal_training_boundary_v15 checks role names and parent logs, not paths.
2. **Silent no-op check.** The prepared policy_qraw1002.json and task_spec.json contain no role path (0 occurrences of a4_roles); the request holds the 4 role-manifest paths, all evo, 0 /home.
3. **Acceptor and classifier.**
   - accept v15 compares `data_sha256` to the request's pins (SHAs only).
   - classify_attempt reads the request's limits and training fields only.
   - Neither compares role paths.
4. **Server run of the real loader** (evo_load_check_v1.py, read-only, run with the uploaded a4_dr_bundle2 modules; evo_load_check_20261112.log):
   - The 4 evo manifests' SHA equal the request pins.
   - formal_data_store_v5.load_group opened the first D0 inputs group (239 records) and the first V0 inputs group (1043 records) under the evo manifest folders, verifying every file's SHA.
   - /proc/self/maps: 2 mapped .npy under /mnt/evo, 0 under /home role stores.

## Non-blocking items
1. Docstring fixed. Step 3 tightened: run derive v2 into RERUN_V1_241 only after amended_state shows qraw1002 terminal, and keep a copy of the v1 folder (RERUN_V1_241_V1_BACKUP_<time>). After the swap, re-run the logic check on the real post-readback amended state.
2. WORK-form acceptance kept on purpose: harmless, and it keeps the record of which forms are legal explicit.
3. Remote v16 now requires (store, role) to be one of the two real pairs. evo241 test (e) therefore exercises this check.
4. Test evidence by run:
   - e241t1: sup15_241 5/5, classify_241 24/24, siteiso_241 5/5.
   - e241t2: evo241 6/6, site241 6/6. Between e241t1 and e241t2 only the two test files changed.
   - e241t3 (after the pair tightening, the only code change since e241t2): evo241 6/6, sup15_241 5/5.
5. test_site241_v1: only the c.BUNDLE line differs (the earlier whole-file diff was a line-ending difference; shown with --strip-trailing-cr now).
6. Before the first LIVE4 launch: re-run verify_roles241_v1 on the evo copies. Evo removal waits until all LIVE4 attempts are finished.
7. In the first LIVE4 run, check after about 30-60 min that the trainer is out of D state and its update rate is near the 243 rate; codec roots and outputs stay on /home.
