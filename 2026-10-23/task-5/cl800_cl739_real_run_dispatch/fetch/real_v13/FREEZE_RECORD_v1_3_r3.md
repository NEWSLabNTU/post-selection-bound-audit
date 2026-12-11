# 策略流程代码 v1.3 冻结记录（CL739；定稿，待签）

- **本记录（`FREEZE_RECORD_v1_3_r3.md`，未签）取代 r2**（`FREEZE_RECORD_v1_3_r2.md` 0e4c5fd1…），依据补充 13（37172d01…）与其裁定（`RULING_SUPP13_STOP_LINEREFS.md` 28f4148a…）。r3 只改记录文字，代码与包同 r2。
  - **最终部署包第二版**：`V1_3_PACKAGE_CL739_final2.tar`，SHA-256 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a，49 个文件。代码树 `v1_3_final2/code/`，逐文件摘要见 `V1_3_FINAL2_FILE_SHA.txt`。
  - **与最终包（dc4a9af0…）的差异只有两个文件**：`cl162/s07_watchdog.py`（deeaf577 → b172368d，超时处置）与 `cl162/run_planted.py`（711fa069 → d5f5ab0d，两份 05 文件的发布方式）。其余 47 个文件逐字节相同，含 07 冻结候选副本。差异见 `records/final2_vs_final.diff`。
  - **当前事实**：包内 07 副本 `inputs/addendum07_bound.md` 就是 07 冻结候选。真实运行时，解锁里的 `addendum07_sha256` 必须等于它的摘要 cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839。
  - 下面各版原文里“仍是测试值”“冻结时把该文件换成冻结版 07”一类句子不改，由本条取代。
  - 若 07 在签字前再改，只换包内这一份副本，并重跑相关检查（P31 与恒等组读数比较）。
  - **代码行引用**：下面各版原文一字未改。其中“文件名加冒号加行号”与“冒号加行号”形式的引用共 90 处，各按所在一节写明的版本读（版本对照句按句中点名的版本）；它们在 final2 里对应的行见紧接的对照表。v1_3 段里“下文 run_planted.py:NN 形式的行号仍然成立”只对最终包成立；final2 的 `run_planted.py` 有 582 行，比最终包多 10 行，那句由本条与对照表取代。
  - **时限常量**：final2 里 `S07_TIMEOUT_S = 3600` 在 `run_planted.py` 第 49 行。下文 v1_3 段与“补充 09”第 6 条勘误里说的“第 48 行”指最终包。
  - **241 上的确认**：final2 照真实链的启动方式跑过，测试、故障注入与恒等组的结果见 `DELIVERY_SUPP12_CL739.md`，数见下文“补充 09”一节新增的 final2 证据。补充 13 的只读核对（SSH #3294，2026-11-30T02:51:06+08:00）：本账号下命令行含 `s07_watchdog` 的进程为 0。
  - **状态**：定稿，待签。负责人签字与外部时间戳推送之前不是冻结版。

**代码行引用对照表**（`supp13/tools/make_record_r3.py` 生成，`supp13/tools/check_lineref_table.py` 核对）。“行”是本记录（r3）的行号；“所指版本”按引用所在一节写明的版本。各版字节取自本机的包：r1 `V1_3_PACKAGE_CL739_candidate.tar`（dcddc905…）、r2 `V1_3_PACKAGE_CL739_candidate_r2.tar`（4b45573b…）、r3 `V1_3_PACKAGE_CL739_candidate_r3.tar`（637fcb96…）、r4 `V1_3_PACKAGE_CL739_candidate_r4.tar`（d31d131d…）、r5 `V1_3_PACKAGE_CL739_candidate_r5.tar`（d22ab0cc…）；final2 取自 `V1_3_PACKAGE_CL739_final2.tar`（4fda9784…），其中被引用文件的摘要：`core.py` ba43d12e、`driver_planted.py` 2b9c5ceb、`planted.py` ecec6b75、`readout.py` 092f2c96、`run_planted.py` d5f5ab0d、`s07_watchdog.py` b172368d、`stage0.py` a1da2dc2、`supp07.py` 2e7905a7。

| 行 | 引用 | 所指版本 | 文件与摘要 | 该版该行 | final2 行 | final2 该行 |
|---|---|---|---|---|---|---|
| 139 | `:404` | r2 | run_planted.py 4284b00d | `mark('report written')` | 441 | `mark('report written')` |
| 141 | `run_planted.py:128` | r2 | run_planted.py 4284b00d | `def grid_check(feat_dir):` | 148 | `def grid_check(feat_dir):` |
| 141 | `:158` | r2 | run_planted.py 4284b00d | `def pre_checks(a):` | 178 | `def pre_checks(a):` |
| 141 | `:162` | r2 | run_planted.py 4284b00d | `grid_check(a.features)` | 182 | `grid_check(a.features)` |
| 141 | `:259` | r1 | run_planted.py eccbdbde | `derived = P.derive(dev, lab, perms, a.policy, plant)` | 328 | `derived = P.derive(dev, lab, perms, a.policy, plant)` |
| 141 | `:291` | r2 | run_planted.py 4284b00d | `derived = P.derive(dev, lab, perms, a.policy, plant)` | 328 | `derived = P.derive(dev, lab, perms, a.policy, plant)` |
| 155 | `run_planted.py:128` | r1 | run_planted.py eccbdbde | `def pre_checks(a):` | 178 | `def pre_checks(a):` |
| 155 | `:240` | r1 | run_planted.py eccbdbde | `st = pre_checks(a)                                  # every refusal happens here, before any array is read` | 303 | `st = pre_checks(a)                                  # every refusal happens here, before any array is read` |
| 155 | `:103` | r1 | run_planted.py eccbdbde | `def open_real(path, feat_dir, header_bytes, header, unlock):` | 123 | `def open_real(path, feat_dir, header_bytes, header, unlock):` |
| 155 | `:259` | r1 | run_planted.py eccbdbde | `derived = P.derive(dev, lab, perms, a.policy, plant)` | 328 | `derived = P.derive(dev, lab, perms, a.policy, plant)` |
| 155 | `:271` | r1 | run_planted.py eccbdbde | `header = copy.deepcopy(derived['header'])` | 340 | `header = copy.deepcopy(derived['header'])` |
| 156 | `planted.py:223` | r1 | planted.py ecec6b75 | `def family1_window(w, draw, L):` | 223 | `def family1_window(w, draw, L):` |
| 156 | `:235` | r1 | planted.py ecec6b75 | `def family2_successor(objs, draw, rec, role):` | 235 | `def family2_successor(objs, draw, rec, role):` |
| 156 | `:313` | r1 | planted.py ecec6b75 | `def derive(dev, lab, perms, policy, plant):` | 313 | `def derive(dev, lab, perms, policy, plant):` |
| 157 | `planted.py:223` | r1 | planted.py ecec6b75 | `def family1_window(w, draw, L):` | 223 | `def family1_window(w, draw, L):` |
| 157 | `:235` | r1 | planted.py ecec6b75 | `def family2_successor(objs, draw, rec, role):` | 235 | `def family2_successor(objs, draw, rec, role):` |
| 157 | `:248` | r1 | planted.py ecec6b75 | `def substitutes(ids, succ):` | 248 | `def substitutes(ids, succ):` |
| 158 | `run_planted.py:298` | r1 | run_planted.py eccbdbde | `r = C.nested(dev, derived, s, a.policy, cfg, fitlog, keep_del_scores=(a.policy == 'P_del'))` | 367 | `r = C.nested(dev, derived, s, a.policy, cfg, fitlog, keep_del_scores=(a.policy == 'P_del'))` |
| 158 | `core.py:455` | r1 | core.py ba43d12e | `self.y = lab['D'][s, 0, rows]` | 455 | `self.y = lab['D'][s, 0, rows]` |
| 158 | `core.py:703` | r1 | core.py ba43d12e | `cands = candidate_table(dev, lab, si, kind, train_days, scored)` | 703 | `cands = candidate_table(dev, lab, si, kind, train_days, scored)` |
| 158 | `:264` | r1 | run_planted.py eccbdbde | `rep = RP.Reporter(dev, derived, P.DELTA_MM, SI, opts)` | 333 | `rep = RP.Reporter(dev, derived, P.DELTA_MM, SI, opts)` |
| 159 | `planted.py:117` | r1 | planted.py ecec6b75 | `def size_swap(self, m):` | 117 | `def size_swap(self, m):` |
| 159 | `:101` | r1 | planted.py ecec6b75 | `self.coef[form] = {k: (k * DELTA_MM / A if a_valid(A) else None) for k in GRIDS[form] if k > 0}` | 101 | `self.coef[form] = {k: (k * DELTA_MM / A if a_valid(A) else None) for k in GRIDS[form] if k > 0}` |
| 159 | `:103` | r1 | planted.py ecec6b75 | `self.coef['neg'] = {NEG_K: a8}` | 103 | `self.coef['neg'] = {NEG_K: a8}` |
| 159 | `:135` | r1 | planted.py ecec6b75 | `def plant(self, form, k):` | 135 | `def plant(self, form, k):` |
| 159 | `driver_planted.py:83` | r1 | driver_planted.py 2b9c5ceb | `def plan_stage1(grids, valid):` | 83 | `def plan_stage1(grids, valid):` |
| 160 | `planted.py:351` | r1 | planted.py ecec6b75 | `def V_of(dev, acts, plant):` | 351 | `def V_of(dev, acts, plant):` |
| 161 | `planted.py:159` | r1 | planted.py ecec6b75 | `def gate_of(values):` | 159 | `def gate_of(values):` |
| 161 | `:167` | r1 | planted.py ecec6b75 | `def sign_of(window_id):` | 167 | `def sign_of(window_id):` |
| 161 | `:75` | r1 | planted.py ecec6b75 | `z = [LB._z(np.asarray(X[:, X_OI_NAMES.index(c)], dtype=np.float64), w_oi) for c in MAIN_COLS]` | 75 | `z = [LB._z(np.asarray(X[:, X_OI_NAMES.index(c)], dtype=np.float64), w_oi) for c in MAIN_COLS]` |
| 161 | `:77` | r1 | planted.py ecec6b75 | `f_nc = MAIN_A[0] * np.tanh(z[0]) + MAIN_A[1] * z[1] + MAIN_A[2] * z[2] * (z[3] > 0)` | 77 | `f_nc = MAIN_A[0] * np.tanh(z[0]) + MAIN_A[1] * z[1] + MAIN_A[2] * z[2] * (z[3] > 0)` |
| 161 | `:78` | r1 | planted.py ecec6b75 | `fd_nc = DEL_A[0] * np.tanh(zo[0]) + DEL_A[1] * zo[1]` | 78 | `fd_nc = DEL_A[0] * np.tanh(zo[0]) + DEL_A[1] * zo[1]` |
| 161 | `:109` | r1 | planted.py ecec6b75 | `def _center(v, starts, lens):` | 109 | `def _center(v, starts, lens):` |
| 162 | `driver_planted.py:106` | r1 | driver_planted.py 2b9c5ceb | `def plan_stage3(ladders, feasible, existing):` | 106 | `def plan_stage3(ladders, feasible, existing):` |
| 162 | `:501` | r1 | driver_planted.py 2b9c5ceb | `def run(self):` | 501 | `def run(self):` |
| 163 | `run_planted.py:72` | r1 | run_planted.py eccbdbde | `def check_unlock(header_bytes, header, a):` | 78 | `def check_unlock(header_bytes, header, a):` |
| 163 | `readout.py:97` | r1 | readout.py 092f2c96 | `def recovered(U, V, Vref, delta, M):` | 97 | `def recovered(U, V, Vref, delta, M):` |
| 163 | `:179` | r1 | readout.py 092f2c96 | `def ladder(self, name, policy, form):` | 179 | `def ladder(self, name, policy, form):` |
| 163 | `:206` | r1 | readout.py 092f2c96 | `def negative_control(self):` | 206 | `def negative_control(self):` |
| 163 | `:224` | r1 | readout.py 092f2c96 | `def position(real, zeros):` | 224 | `def position(real, zeros):` |
| 163 | `:281` | r1 | readout.py 092f2c96 | `def trigger(self, real_U):` | 281 | `def trigger(self, real_U):` |
| 163 | `:315` | r1 | readout.py 092f2c96 | `def family2_check(self, ladders, feasible, followup_ran):` | 315 | `def family2_check(self, ladders, feasible, followup_ran):` |
| 163 | `:386` | r1 | readout.py 092f2c96 | `def classes(self, ladders, neg):` | 386 | `def classes(self, ladders, neg):` |
| 165 | `stage0.py:33` | r1 | stage0.py a1da2dc2 | `def adjacent_pairs(dev, objects):` | 33 | `def adjacent_pairs(dev, objects):` |
| 165 | `:97` | r1 | stage0.py a1da2dc2 | `def overlap(dev, objects, pairs):` | 97 | `def overlap(dev, objects, pairs):` |
| 165 | `:133` | r1 | stage0.py a1da2dc2 | `def expected_check(S_per_draw, sum_iw, draws):` | 133 | `def expected_check(S_per_draw, sum_iw, draws):` |
| 165 | `:214` | r1 | stage0.py a1da2dc2 | `lhs, rhs = 2 * (s2 - s1), den` | 214 | `lhs, rhs = 2 * (s2 - s1), den` |
| 165 | `:271` | r1 | stage0.py a1da2dc2 | `raise SystemExit('REFUSED: retention on the real object IDs needs --retention-gate (PUSH63_DONE.md copy) '` | 271 | `raise SystemExit('REFUSED: retention on the real object IDs needs --retention-gate (PUSH63_DONE.md copy) '` |
| 189 | `run_planted.py:128` | r2 | run_planted.py 4284b00d | `def grid_check(feat_dir):` | 148 | `def grid_check(feat_dir):` |
| 189 | `:162` | r2 | run_planted.py 4284b00d | `grid_check(a.features)` | 182 | `grid_check(a.features)` |
| 200 | `run_planted.py:405` | r3 | run_planted.py b330a086 | `if a.family == 1 and a.draw == 0 and a.level == 0:` | 456 | `if a.family == 1 and a.draw == 0 and a.level == 0:` |
| 200 | `supp07.py:97` | r3 | supp07.py 95452607 | `class Level:` | 98 | `class Level:` |
| 200 | `:136` | r3 | supp07.py 95452607 | `def center(self, raw):` | 137 | `def center(self, raw):` |
| 200 | `:181` | r3 | supp07.py 95452607 | `def pairs(self):` | 182 | `def pairs(self):` |
| 200 | `:62` | r3 | supp07.py 95452607 | `class Structure:` | 63 | `class Structure:` |
| 200 | `:206` | r3 | supp07.py 95452607 | `def aggregate(st, pairs, vals):` | 207 | `def aggregate(st, pairs, vals):` |
| 200 | `:224` | r3 | supp07.py 95452607 | `def units(st, pairs):` | 225 | `def units(st, pairs):` |
| 201 | `supp07.py:206` | r3 | supp07.py 95452607 | `def aggregate(st, pairs, vals):` | 207 | `def aggregate(st, pairs, vals):` |
| 201 | `:351` | r3 | supp07.py 95452607 | `def compute(dev, derived, objects, surf, policy, M=M_REF, registered=19):` | 356 | `def compute(dev, derived, objects, surf, policy, M=M_REF, registered=19):` |
| 202 | `supp07.py:47` | r3 | supp07.py 95452607 | `def perm_window(stream, m, w, L):` | 48 | `def perm_window(stream, m, w, L):` |
| 203 | `supp07.py:235` | r3 | supp07.py 95452607 | `def position(real, ref):` | 239 | `def position(real, ref):` |
| 204 | `supp07.py:298` | r3 | supp07.py 95452607 | `def item6(lv, ids_any):` | 302 | `def item6(lv, ids_any):` |
| 205 | `supp07.py:310` | r3 | supp07.py 95452607 | `def item7(lv, ids):` | 314 | `def item7(lv, ids):` |
| 206 | `supp07.py:333` | r3 | supp07.py 95452607 | `def item8_beta(lv, F, src=None):` | 338 | `def item8_beta(lv, F, src=None):` |
| 206 | `:428` | r3 | supp07.py 95452607 | `elif kbar < 0:` | 433 | `elif kbar < 0:` |
| 219 | `run_planted.py:433` | r4 | run_planted.py 90c965f6 | `with open(os.path.join(a.out, 'DONE.json'), 'w', encoding='utf-8') as f:` | final2 中已无此语句 | 对应语句在第 443 行：`with atomic_output(os.path.join(a.out, 'DONE.json')) as f:`；补充 12 把 DONE.json 改为先写同目录临时文件、再原子替换 |
| 219 | `:442` | r4 | run_planted.py 90c965f6 | `json.dump(dict(sorted(man.items())), f, indent=1, sort_keys=True)` | 452 | `json.dump(dict(sorted(man.items())), f, indent=1, sort_keys=True)` |
| 219 | `:451` | r4 | run_planted.py 90c965f6 | `section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock']), s07_inject, mark)` | 462 | `section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock']), s07_inject, mark)` |
| 219 | `:458` | r4 | run_planted.py 90c965f6 | `def section3_phase(a, dev, derived, objects, surf, binding, inject, mark):` | 497 | `def section3_phase(a, dev, derived, objects, surf, binding, inject, mark):` |
| 220 | `:508` | r4 | run_planted.py 90c965f6 | `os.replace(tmp, final)` | 556 | `os.replace(tmp, final)` |
| 221 | `:48` | r4 | run_planted.py 90c965f6 | `S07_TIMEOUT_S = 3600      # basis: 198 s measured for the G_direct identity run on 241 under load 17-65 (CL739 supp 07), ~18x` | final2 中已无此语句 | 对应语句在第 49 行：`S07_TIMEOUT_S = 3600      # basis: section-3 duration of the identity runs on 241, supp 07-09 (tools/s3_durations.py): G_direct max 214.5 s, P_del max 33.3 s; 3600 s = 16.8x the max`；时限注释在最终包改写（补充 11），常量值未变 |
| 225 | `supp07.py:225` | r4 | supp07.py 2e7905a7 | `def units(st, pairs):` | 225 | `def units(st, pairs):` |
| 226 | `run_planted.py:43` | r4 | run_planted.py 90c965f6 | `'feasibility_record_sha256', 'addendum07_sha256')` | 44 | `'feasibility_record_sha256', 'addendum07_sha256')` |
| 226 | `:47` | r4 | run_planted.py 90c965f6 | `ADDENDUM07_BOUND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'inputs', 'addendum07_bound.md')` | 48 | `ADDENDUM07_BOUND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'inputs', 'addendum07_bound.md')` |
| 226 | `:107` | r4 | run_planted.py 90c965f6 | `if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:` | 108 | `if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:` |
| 226 | `:112` | r4 | run_planted.py 90c965f6 | `def addendum07_binding(real, unlock):` | 113 | `def addendum07_binding(real, unlock):` |
| 227 | `supp07.py:323` | r4 | supp07.py 2e7905a7 | `out.append(num / den if den > 0 else 'undefined')   # every window scale 0: undefined (07 s3 item 7)` | 323 | `out.append(num / den if den > 0 else 'undefined')   # every window scale 0: undefined (07 s3 item 7)` |
| 243 | `:433` | r5 | run_planted.py 439c69eb | `with open(os.path.join(a.out, 'DONE.json'), 'w', encoding='utf-8') as f:` | final2 中已无此语句 | 对应语句在第 443 行：`with atomic_output(os.path.join(a.out, 'DONE.json')) as f:`；补充 12 把 DONE.json 改为先写同目录临时文件、再原子替换 |
| 243 | `:441` | r5 | run_planted.py 439c69eb | `with open(os.path.join(a.out, 'MANIFEST.json'), 'w', encoding='utf-8') as f:` | final2 中已无此语句 | 对应语句在第 451 行：`with atomic_output(os.path.join(a.out, 'MANIFEST.json')) as f:`；补充 12 把 MANIFEST.json 改为先写同目录临时文件、再原子替换 |
| 244 | `:452` | r5 | run_planted.py 439c69eb | `section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock']), s07_inject, mark)` | 462 | `section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock']), s07_inject, mark)` |
| 244 | `:487` | r5 | run_planted.py 439c69eb | `def section3_phase(a, dev, derived, objects, surf, binding, inject, mark):` | 497 | `def section3_phase(a, dev, derived, objects, surf, binding, inject, mark):` |
| 244 | `:509` | r5 | run_planted.py 439c69eb | `wd = start_watchdog(final, a.s07_timeout_s, template)` | 519 | `wd = start_watchdog(final, a.s07_timeout_s, template)` |
| 244 | `:460` | r5 | run_planted.py 439c69eb | `def start_watchdog(final, timeout_s, template):` | 470 | `def start_watchdog(final, timeout_s, template):` |
| 246 | `:548` | r5 | run_planted.py 439c69eb | `stop_watchdog(wd)` | 558 | `stop_watchdog(wd)` |
| 246 | `:564` | r5 | run_planted.py 439c69eb | `stop_watchdog(wd)` | 574 | `stop_watchdog(wd)` |
| 250 | `:122` | r5 | s07_watchdog.py deeaf577 | `os._exit(code)` | 129 | `os._exit(code)` |
| 273 | `:48` | r5 | run_planted.py 439c69eb | `S07_TIMEOUT_S = 3600      # basis: G_direct identity run on 241: 198 s (supp 07, load 17-65), 538 s (supp 08, load 16-25); ~6.7x the larger` | final2 中已无此语句 | 对应语句在第 49 行：`S07_TIMEOUT_S = 3600      # basis: section-3 duration of the identity runs on 241, supp 07-09 (tools/s3_durations.py): G_direct max 214.5 s, P_del max 33.3 s; 3600 s = 16.8x the max`；时限注释在最终包改写（补充 11），常量值未变 |
| 274 | `run_planted.py:48` | r5 | run_planted.py 439c69eb | `S07_TIMEOUT_S = 3600      # basis: G_direct identity run on 241: 198 s (supp 07, load 17-65), 538 s (supp 08, load 16-25); ~6.7x the larger` | final2 中已无此语句 | 对应语句在第 49 行：`S07_TIMEOUT_S = 3600      # basis: section-3 duration of the identity runs on 241, supp 07-09 (tools/s3_durations.py): G_direct max 214.5 s, P_del max 33.3 s; 3600 s = 16.8x the max`；时限注释在最终包改写（补充 11），常量值未变 |
| 275 | `:456` | r5 | run_planted.py 439c69eb | `S07_INJECTS = ('load', 'compute', 'write', 'partial', 'hang', 'sigblock', 'sleep', 'oom')` | 466 | `S07_INJECTS = ('load', 'compute', 'write', 'partial', 'hang', 'sigblock', 'sleep', 'oom')` |
| 275 | `:519` | r5 | run_planted.py 439c69eb | `if inject == 'sigblock':                         # supplement 09 r3: a hang no signal handler ever ends` | 529 | `if inject == 'sigblock':                         # supplement 09 r3: a hang no signal handler ever ends` |

- 下面是 r2 的取代说明原文：
- **本记录（FREEZE_RECORD_v1_3_r2.md，未签）取代 FREEZE_RECORD_v1_3.md（8a1c184d…）。** 依据补充 12（bfbf490f…）。
  - 最终部署包第二版（第二次构建）V1_3_PACKAGE_CL739_final2.tar，SHA-256 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a。目录 v1_3_final2/code/，逐文件摘要 V1_3_FINAL2_FILE_SHA.txt。
  - 对前版 dc4a9af0…，仅 cl162/s07_watchdog.py 的超时处置与 cl162/run_planted.py 的两份 05 文件发布方式有改动。其余 47 个文件相同，含 07 冻结候选（cc02811c…）。差异见 records/final2_vs_final.diff。
  - 旧版 241 记录见 DELIVERY_SUPP11_CL739.md。第二版的验收状态以补充 12 的独立运行记录为准。待负责人签字与时间戳推送。
- 下面是 v1_3 版（`FREEZE_RECORD_v1_3.md` 8a1c184d…）的取代说明原文：
- **本记录（`FREEZE_RECORD_v1_3.md`）取代** 候选 r5（`FREEZE_RECORD_v1_3_CANDIDATE_r5.md` 42199902…）与定稿稿（`FREEZE_RECORD_v1_3_FINAL_DRAFT.md` 96ff3a33…），依据补充 11（85ec88de…）。
  - **最终部署包**：`V1_3_PACKAGE_CL739_final.tar`，SHA-256 dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48，49 个文件。代码树 `v1_3_final/code/`，逐文件摘要见 `V1_3_FINAL_FILE_SHA.txt`。
  - **与 r5 包（d22ab0cc…）的差异只有两个文件**（`records/compare_r5_final.out`；检查 `tools/check_final_package.py`，输出 `records/check_final_package_run1.out`）：
    - `cl162/run_planted.py`（439c69eb → 711fa069）：只改第 48 行的时限注释，行数不变，下文 `run_planted.py:NN` 形式的行号仍然成立。新旧两份的 `ast.dump` 相同。
    - `inputs/addendum07_bound.md`（ece1c6bb → cc02811c…）：换成补充说明 07 冻结候选 v1.0（`T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md`）的确切字节，摘要 cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839。
    - 其余 47 个文件与 r5 逐字节相同，包括被 fix1 取代、留在树里不运行的测试。
  - **当前事实**：包内 07 副本就是 07 冻结候选。真实运行时，解锁里的 `addendum07_sha256` 必须等于上面的摘要 cc02811c…。下面各版原文里“仍是测试值”“冻结时把该文件换成冻结版 07”一类句子不改，由本条取代。若 07 在签字前再改，只换包内这一份副本，并照补充 11 第 0 节重跑相关检查。
  - **241 上的确认**：最终包照真实链的启动方式跑过一遍；测试与恒等组的结果见 `DELIVERY_SUPP11_CL739.md`。
  - **状态**：定稿，待签。负责人签字与外部时间戳推送之前不是冻结版。
- 下面是候选 r5 与更早版本的原文：
- **r5 取代 r4**（`FREEZE_RECORD_v1_3_CANDIDATE_r4.md` ed80012b…），依据补充 09 r3（0c60691c…；它取代补充 09 r2 a27d276b…）。
  - 代码树 `v1_3_r5/code/`，包 `V1_3_PACKAGE_CL739_candidate_r5.tar`（d22ab0cc…，49 个文件）。
  - 与 r4 相比（`records/compare_r4_r5_final.out`）：
    - 改 `cl162/run_planted.py`（90c965f6 → 439c69eb）；
    - 新增 `cl162/s07_watchdog.py`（deeaf577…）、`tests/test_cl739_supp09_r3.py`（fbc57be3…，被 fix1 取代、留在树里不运行）、`tests/test_cl739_supp09_r3_fix1.py`（6ec18f05…）、`tests/standin_sigalrm_sigblock.py`（ff076b57…）；
    - `driver_planted.py`、`readout.py`、`supp07.py` 与其余文件逐字节相同。
  - r5 的改动见文末“补充 09”一节。它取代下文“补充 08”一节第 3 条（时限）的做法，并补充第 4 条（驱动判定）。
  - 07 冻结并推送之后才定稿；`inputs/addendum07_bound.md` 仍是测试值（ece1c6bb…）。
- 下面是 r4 的原文：

# 策略流程代码 v1.3 冻结记录候选 r4（CL739；未冻结）

- **r4 取代 r3**（`FREEZE_RECORD_v1_3_CANDIDATE_r3.md` 828f02c6…），按补充 08 r2（49dc3ab5…）。代码树 `v1_3_r4/code/`，包 `V1_3_PACKAGE_CL739_candidate_r4.tar`（d31d131d…，45 个文件）；与 r3 相比（`records/compare_r3_r4.out`）：改 `cl162/run_planted.py`（b330a086 → 90c965f6）与 `cl162/supp07.py`（95452607 → 2e7905a7），新增 `inputs/addendum07_bound.md`（ece1c6bb…，**测试值**）与 `tests/test_cl739_supp08_r2.py`（f1f0e39a…）；`driver_planted.py`、`readout.py` 与其余文件逐字节相同。文中凡写“补充说明 07 草稿 v0.14”处，读作“冻结版 07（摘要由解锁绑定）”；r4 的定义口径照 07 草稿 v0.17 第 3 节（f33459d6…，待签）。r4 的改动见文末“补充 08”一节，它取代下文“补充 07”一节里第 1 节第 7 条的处置。07 冻结并推送之后才定稿。
- 下面是 r3 的原文：
- **r3 取代 r2**（`FREEZE_RECORD_v1_3_CANDIDATE_r2.md` 7dc69892…）。r3 只加补充 07：补充说明 07 草稿 v0.14（c91eac73…，负责人 2026-11-29 01:06 签字）第 3 节读数的实现（见文末“补充 07”一节）。代码树 `v1_3_r3/code/`，包 `V1_3_PACKAGE_CL739_candidate_r3.tar`（637fcb96…，43 个文件）；与 r2 包相比：新增 `cl162/supp07.py`（95452607…）与 `tests/test_cl739_supp07.py`（7e6c5fc1…），`cl162/run_planted.py` 改（4284b00d → b330a086…：只在恒等运行分支里、已有输出写完之后加 17 行调用），其余文件逐字节相同（`V1_3_R3_FILE_SHA.txt`）。r2 所列 `run_planted.py` 的行号在 `:404`（`mark('report written')`）之前都不变，之后后移 17 行。07 冻结版推送之后才定稿。
- 下面是 r2 的原文（r2 取代 r1 的说明保留）：
- **取代** `FREEZE_RECORD_v1_3_CANDIDATE.md`（b5353b35…）。r2 只加补充 05 的三件事（本节下面三条与“补充 05”一节）；其余照原文。代码树改为 `v1_3_r2/code/`，包 `V1_3_PACKAGE_CL739_candidate_r2.tar`（4b45573b…，41 个文件）；与 r1 包相比只改 `cl162/run_planted.py`（eccbdbde → 4284b00d），新增 `inputs/FEASIBILITY_RECORD_MACHINE.md`（5edaea1e…）与 `tests/test_cl739_supp05.py`（8717da3d…）。下文 `run_planted.py` 的行号指 r1 字节（eccbdbde）；r2 在 `pre_checks` 之前插入了 `grid_check`（`run_planted.py:128`），`pre_checks` 移到 `:158`，其首个语句 `:162` 调用 `grid_check`；r1 中 `pre_checks` 之后的各行在 r2 里后移 32 行（例如派生调用 r1 `:259` → r2 `:291`）。仍等补充 07，不定稿。
- 状态：**候选**，不是冻结版。冻结要：审查方把关、GPT 一侧最终差异审阅一次、负责人签字、与补充说明 05 一起推送外部时间戳（派发 CL739 r2 第 8 节所列次序）。本文件写成后不原地改；改动另存新名。
- 依据：补充说明 05 冻结版（dcd7b4bc…）；补充说明 06 冻结版（866ddea8…；正文与草稿 v0.2 d61a8b9e… 相同，代码按 v0.2 写，两份摘要都记在 `planted.py`）；推导 v1.2（ab928e37…）；派发 CL739 r2（90f46493…）与补充 01（c11a4306…）；负责人 21:22 更正一。
- 底：v1.2 部署包 `deploy_v1_2_cl224.tar`（50755974…）。v1.2 的代码与 241 部署目录没有改；v1.3 是新目录 `T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\`，部署包与逐文件 SHA 见 `SHA256SUMS_CL739.txt` 与 `V1_3_FILE_SHA.txt`。
- 与 v1.2 的差别：`core.py` 只在 `nested()` 加了默认关闭的参数 `keep_del_scores`（只保存本来就算出的外折预测分）；新增 `planted.py`、`run_planted.py`、`stage0.py`、`object_ids.py`、`readout.py`、`driver_planted.py`、`tests/test_cl739_r2.py`；`inputs/` 新增补充说明 05 冻结版副本与两份机时依据文件。其余 v1.2 文件逐字节相同。

行号指本候选所列 SHA 的文件（由 `tools/locate_lines.py` 从最终字节生成，输出 `records/locate_lines_final.out`）；“证据”指 `tests/test_cl739_r2.py` 的检查编号（本机与 241 的运行输出见报告）。

## 补充说明 05 第 7 节逐项

文件 SHA 前 8 位：`run_planted.py` eccbdbde、`planted.py` ecec6b75、`stage0.py` a1da2dc2、`readout.py` 092f2c96、`driver_planted.py` 2b9c5ceb、`core.py` ba43d12e（全长见 `V1_3_FILE_SHA.txt`）。行号由 `tools/locate_lines.py` 生成（`records/locate_lines_final.out`）。证据列的编号是 `tests/test_cl739_r2.py`（P01–P16）与 `tests/test_cl739_p17_r3.py`（P17）的检查；本机与 241 的输出见报告第 4 节。

| 第 7 节所列 | 实现位置 | 合成证据 |
|---|---|---|
| 派生只在读表入口之后、在内存里进行，派生表不带合成标记 | `run_planted.py:128` `pre_checks`（表头读一次，解锁、可行性、注入检查都在读数组之前），`:240` 调用；`:103` `open_real`；`:259` 在内存里派生；`:271` 派生表头 = 打开的表头（真实表无合成标记）；派生数组从不写盘 | P01（v1 解锁在读数组前拒绝；真实格式表 `synthetic` = false、`delta_source` = 登记 Δ；合成表仍合成；`--out` 无派生字节，检出器对写盘的派生 D 报出） |
| 抽次 0 的派生数组与原数组逐字节相同 | `planted.py:223` `family1_window`、`:235` `family2_successor` 的抽次 0 分支；`:313` `derive`（零档不加任何量） | P02（两族 × 两策略逐字节相同；改一个元素即不等） |
| 两族各一个已知映射的合成例子（含删除表与三系统共用），第二族的例子含对象集合不变的相邻窗口；两角色独立（2×2 同时互换 1/4）；删去一个对象至多一个换替身（06 §1） | 第一族 `planted.py:223`；第二族 `:235`、`:248` `substitutes`；`Permutations.index_arrays` 一组源行用于三系统、三指标与删除表 | P03（共用映射；均匀独立）、P04（对象集合不变的相邻窗口映射相同；按窗口重抽即变；删去一个对象至多 1 个换替身，05 原构造 13 个；同时互换 0.2459 对 1/4，共用 σ 0.291 对 7/24；7 取 4 的 24 个双射均匀） |
| 派生标签到达训练、内层选择与外折打分三处 | `run_planted.py:298` 把派生表交给 `core.nested`（训练目标 `core.py:455`，内层候选 `core.py:703`），`:264` 报告器用派生表 | P07（训练表摘要、内层所选 U、外折 U 都等于派生表上的值，不等于原表的） |
| 大小的线性缩放与阶段 0 的停止条件 | `planted.py:117` `size_swap`，`:101` a_k，`:103` 负对照系数 a₈，`:135` `plant`（A 非正有限 → `LadderNotRun`）；`driver_planted.py:83` 阶段 1 清单跳过该阶梯 | P06 |
| V、V_ref 在各植入面上的计算 | `planted.py:351` `V_of`；`readout.py` `Reader.cell`（V_ref = 同族同抽次零档动作在同一面上） | P09（手算已知答案） |
| 门、符号与第二族置换的规则 | `planted.py:159` `gate_of`（第 7 型、严格大于），`:167` `sign_of`，`:75` z（`labels._z`），`:77`–`:78` 两个公式，`:109` 窗内中心化 | P05（公式与独立重算；门与 numpy linear 相同；构造数上“≥”与其他分位算法给出不同结果；符号）。**P05.gate 一项在 r2 夹具上失败**：夹具在分位数处没有并列（报告第 4 节，待裁） |
| 阶段 3 的组由驱动在阶段 2 之后算出 | `driver_planted.py:106` `plan_stage3`，`:501` `run` 中阶段 2 之后调用 `readout.Reader.l1_decisions` | P13（`plan_stage3` 逐项等于条文推出的 8 组；不可行策略无第二族组；整链） |
| 失败的解锁、缺抽次、全弃权、没有 L₁ 各分支在真实读取前跑过 | 解锁 `run_planted.py:72`；读数 `readout.py:97`、`:179`、`:206`、`:224`、`:281`、`:315`、`:386` | P11（12 种单字段改动全部拒绝）；P15（缺抽次 NA、全弃权、无 L₁、非单调、边界不一致、负对照两款、优先次序、触发、第二族“未判定”） |
| `own` 与两个变体路径在合成表上的输出与 v1.2 逐字节相同 | 见下一节 | P03（202 个文件） |
| （06 / 推导 v1.2 / 补充 01–02）阶段 0 的计数、整数式、重合分布与期望核对 | `stage0.py:33` 相邻对，`:97` 重合，`:133` 期望核对，`:214` 整数式，`:271` 真实编号的闸门 | P16、P17 r3 |

## 种子表

- 第一族：每个可替换窗口 widx = w、抽次 j ≥ 1：`numpy.random.Generator(PCG64(SeedSequence([739, 1, j, w])))`，先 `permutation(14)` 得 π，再 `permutation(L_w)` 得 ρ；抽次 0 为恒等。派生 D'(w, p, i) = D(w, π[p], ρ[i])，删除表 G'(w, p) = G(w, π[p])，三个系统、三个指标共用。
- 第二族：抽次 j ≥ 1、录制序号 r（`Dev.rec_names`，按 UTF-8 字节排序）、角色（0 槽位、1 候选）：`Generator(PCG64(SeedSequence([739, 2, j, r, 角色])))`，`p = permutation(n)` 作用在该录制该角色出现过的对象编号（UTF-8 字节排序）上，σ(obj[k]) = obj[p[k]]；抽次 0 为恒等。窗口里对象 o 拿沿 σ 从 o 往后第一个同角色在场对象的收益。
- 被取代的 05 原构造（只用于阶段 0 的披露）：`SeedSequence([739, 5, j, r])`，`random((n, 2))` 给录制内两角色并集上的 (k₁, k₂)。
- 随机流不含策略、系统、档位、形式（P12）。
- 逐抽次的置换摘要（第一族抽次 0–19，特征表绑定）在阶段 0 输出 `stage0.json` 的 `permutation_digests.family1`；第二族的摘要依赖对象编号表，真实对象编号的那一份随真实输入的阶段 0 一起产出（在第 63 次推送与起始时间字段的裁定之后）。

## `own` 与两个变体路径与 v1.2 逐字节相同

- 检查 P03（`test_own_and_variants_identical_to_v12`）：同一合成夹具、同一参数，v1.2（`deploy_v1_2_cl224.tar` 解包）与 v1.3 的 `cl162.run_pipeline` 分别在 `own`、`additive`、`loso_mean --policies G_direct` 下运行，`--out` 与 `--diag-out` 的文件列表与字节全同：75 + 75 + 11 + 30 + 11 = 202 个文件。v1.3 没有给 `run_pipeline.py`、`label_variants.py`、`labels.py`、`report.py` 改一个字节（逐文件 SHA 与 v1.2 相同），新存盘只在 `run_planted.py`。

## 真实运行的前提与必须遵守的事项（在 v1.2 冻结记录同名一节之上）

1. 补充说明 05、06、推导 v1.2 与本记录的冻结版都取得外部时间戳；阶段 0 在真实输入上已经运行（第 63 次推送完成记录核到之后），可行性按推导 v1.2 第 4 节分策略签字。
2. 解锁文件格式 `cl739-planted-derivation-unlock-v1`，键：`accept_real_labels` = true、`label_header_sha256`、`slice_header_sha256`（三项，系统顺序）、`addendum05_sha256`（= dcd7b4bc…）、`freeze_record_v1_3_sha256`、`feasibility_record_sha256`；派生入口同时要求 `--addendum05`、`--freeze-record`、`--feasibility-record` 三个文件，逐个按 SHA 核对。v1 格式的解锁与 `CL162_REAL_LABEL_UNLOCK` 环境变量一律不认。
3. **签字的可行性记录要含两行机器可读的字（请审查方确认这个格式）**：`CL739-FAMILY2 G_direct: 可行` 或 `…: 不可行`，`CL739-FAMILY2 P_del: …`，各恰好一行。驱动与派生入口按这两行排第二族的组，“不可行”的策略的第二族组被拒绝。
4. 驱动以真实模式运行：配置里不得有 `budgets` 与 `rehearsal`（驱动拒绝）；Δ 只接受 3.1852250056378315；首轮的恒等参照目录（`actions/`、`selection/`）与 `report_P7.json`、`report_P8.json` 由运行派发点名。
5. 驱动的选择记录（`driver/selection_record.json`）、标准输出、进度行与 `readout/` 在阶段 3 结束前不读（补充说明 05 第 3 节）。

## 补充 05（r2 新增）

1. **派生前的网格完整性检查**：`run_planted.py:128` `grid_check`，在 `pre_checks` 的第一句调用（`:162`），早于读任何标签数组、早于派生。直接从特征文件 `windows_index.csv` 与 `index_oi.npy` 核：窗口编号与 `row_offset` 连续、`n_rows = 14·L_w` 且 L_w ≥ 1、`index_oi` 的总行数、每窗的行按 (w, o = 1..14 各重复 L_w 次, i = 0..L_w−1 平铺 14 次) 排列（与 `core.variant_binding_check` 同一规则）。不合即 `Refused`，不建输出目录。证据：`test_cl739_supp05.P18GridCheck`（夹具通过；一窗内交换两行、删去一行都拒绝），本机与 241 #3119 都通过；真实特征表 `grid_check` 通过 2,455 个窗口（#3119，`tools/grid_check_real.py` cc8dff73…）。
2. **可行性记录**：派生入口的 `--feasibility-record` 与解锁的 `feasibility_record_sha256` 用审查方的 `T5\cl749_gate_cl739_delivery\FEASIBILITY_RECORD_MACHINE.md`（5edaea1e…；两行 `CL739-FAMILY2 G_direct: 不可行`、`CL739-FAMILY2 P_del: 不可行`，绑定签字页 0b65f82e… 与签字记录）。包里有逐字节副本 `inputs/FEASIBILITY_RECORD_MACHINE.md`。解析：`run_planted.feasibility`（每项恰好一行，否则拒绝）。证据：`P19FeasibilityRecord`（两项都判不可行，两项策略的第二族组都拒绝，第一族组照跑；某行重复或缺失都拒绝）。上面“真实运行的前提”第 3 条的格式问题由此解决。
3. **已知缺陷 P05.gate**：`test_cl739_r2.P05PlantGateSign.test_gate_strict_type7` 在 r2 夹具上失败（夹具分位数处无并列：q = 17.2、开 10 窗、并列 0）。审查方接受（把关记录 `GATE_CL739_DELIVERY.md` 2cb2388f… 第 2 节第 1 条）：并列上的“严格大于”已由 `test_gate_variants_fail` 检验；真实输入分位数处并列为 0。不改检查、不重跑。
4. `own` 与两个变体路径与 v1.2 逐字节相同：P03 在 r2 树上本机与 241 都重跑通过（202 个文件）。

## 补充 07（r3 新增）：补充说明 07 草稿 v0.14 第 3 节的实现

行号指 r3 字节：`supp07.py` 95452607…、`run_planted.py` b330a086…（`tools/locate_lines.py`，`records/locate_lines_supp07.out`）。证据列是 `tests/test_cl739_supp07.py` 的检查（本机 `records/local_tests_supp07_run1.out`；241 `rehearsal_r3_fetch/logs/tests_supp07.log`，15/15 通过）与 241 演练（`REHEARSAL_SUMMARY_CL739_SUPP07.md`）。

| 07 第 3 节 | 实现位置 | 合成证据 |
|---|---|---|
| 第 1 项：恒等运行里的派生表；P_del 删除表 Top-1 槽位级，G_direct 替换表 Top-1 动作对级与槽位边际、候选边际；窗内中心化；成对照第 2 节第 2 项；积；V 与 ρ（V = 0 时无定义）；四级嵌套只计有成对的单位、丢掉的个数照报 | 调用 `run_planted.py:405`（只在第一族、抽次 0、零档）；`supp07.py:97` `Level`（各表各级的条目、权重）、`:136` 中心化、`:181` 成对、`:62` `Structure`（相邻窗口对，用 `stage0.adjacent_pairs`）、`:206` 聚合、`:224` 单位计数 | P20（只有恒等组写文件）；P24 (a)（恒等替身的嵌套 T 与逐对手算相等，差 < 1e-12） |
| 第 2 项：四级嵌套等权与成对等权两种口径；三系统先各算再平均 | `supp07.py:206` `aggregate`（返回两种口径）、`:351` `compute` 中 `mean3` | P24 (a)；演练文件两种口径都在 |
| 第 3 项：M = 999 个第一族置换，独立随机流，协方差与对齐共用；登记抽次 1–19 另报 | `supp07.py:47` `perm_window`（`SeedSequence([739, 11, m, w])`；流 1 复现 `planted.family1_window`）；`compute` 里同一个循环里先算协方差、再用同一批置换算对齐 | P23（流 1 与登记置换相同、流 11 不同；登记抽次 2 的 T 与经 `planted.Permutations` 独立算出的相同） |
| 第 4 项：g、h（全精度，并列两边都算）、(1 + g)/(M + 1)、参照均值与 2.5%、97.5% 分位（第 7 型）、成对数、ρ、成对的时间间隔 | `supp07.py:235` `position`；`compute` 里的 `gaps_s` 与 `units` | P24 (b)（持久成分的表 g = 0，纯噪声表 g = 83/199） |
| 第 6 项：被覆盖条目（任意两窗版）与全部条目的中心化平方训练加权均值之比 | `supp07.py:298` `item6` | P24 第 6、7 项一例（尺度处处相同时为 1） |
| 第 7 项：Σ w²s² ÷ Σ_k (Σ w s)²，s 为窗口尺度 | `supp07.py:310` `item7`（任意两窗版与相邻链版都报） | 同上（尺度相同时等于 n_corr/n_ind） |
| 第 8 项：β_F、β̄_F、k̄_F、反向时 k_{−F}、参照的带符号 k、g′、h′、分位；β̄_F = 0 与 Σ w·F² = 0 的分支；三系统先平均带符号 β 再分支 | `supp07.py:333` `item8_beta`、`compute` 中 `:428` 起的分支 | P24 (c)（主形式 c = 2、稀疏 c = 3、删除 c = −1.5：k̄ 与 c·A(F)/Δ 相符，删除走反向分支、k_{−F} = |c|·A(−F)/Δ）；(d)（投影为零、无定义）；(e)（β = 2、−1、−0.5：按均值 1/6 走同向） |
| 07 第 3 节的“三个级别”（第 6、7 项）与第 7 项的身份版本 | 按第 1 项每项策略所用的表与级别逐个算（P_del 槽位；G_direct 动作对、槽位边际、候选边际），第 7 项两种身份都报；都标明，不在读法之间选 | 见验收计划补充 07 “读法” |

- **种子表新增一条流**：参照置换 `SeedSequence([739, 11, m, w])`，m = 1…999，每个可替换窗口 widx = w，先 `permutation(14)` 得 π、再 `permutation(L_w)` 得 ρ；与登记的第一族流（`[739, 1, j, w]`，j = 1…19）、第二族流（`[739, 2, …]`）、05 原构造（`[739, 5, …]`）不重叠。
- **新文件进“阶段 3 结束前不读”清单**：恒等组输出目录里的 `supp07_readings.json`（07 第 5 节第 6 项把它加到 05 第 3 节阶段 3 一条）。它不写标准输出、不进进度行；`driver_planted.py` 与 `readout.py` 不引用它（P22）。真实运行时与驱动的选择记录、标准输出、读数文件同列。
- **只新增一个文件、已有输出不变**：P21（本机）与 241 演练：同一合成表、真实对象编号表上，r2 与 r3 的两个恒等组 17 个文件逐字节相同，r3 只多 `supp07_readings.json`，`MANIFEST.json` 去掉这一行后与 r2 相同。
- **第 1 节第 7 条的处置**：r3 的写法（07 读数在 `DONE.json` 之前、靠捕获异常）由 r4 取代，见文末“补充 08”一节。
- `own` 与两个变体路径与 v1.2 逐字节相同：P03 在 r3 树上本机与 241 都通过（202 个文件）。

## 补充 08（r4 新增）

行号指 r4 字节：`run_planted.py` 90c965f6…、`supp07.py` 2e7905a7…。

1. **次序（实际做法）**：恒等组（第一族、抽次 0、零档）先写完 05 的全部输出、`DONE.json`（`run_planted.py:433`）、`MANIFEST.json`（`:442`）与计时文件，然后才进入第 3 节阶段（`:451` 调用 `section3_phase`，`:458` 起）；载入计算模块（`from . import supp07`）也在这一阶段之内。05 的全部输出（含 `DONE.json`、`MANIFEST.json`）与 r2 在同一合成表上逐字节相同（P27；本机两项策略）。
2. **第 3 节的状态记录**：就是读数文件 `supp07_readings.json` 本身，最后写出：完成时先写 `supp07_readings.json.partial`、`fsync`，再以原子改名得到最终文件（`:508`），`status` = complete，并记 07 摘要与其来源；失败时写同名文件，`status` = failed，`failed_stage` 为 load / compute / write / timeout，附错误类型、错误与回溯末段、耗时与时限。最终文件缺失（或只有 `.partial`）= 缺失或不完整（进程被杀、内存不足、写到一半后被杀）。按 07 v0.17 第 3 节第 9 项：状态不是“完成”或缺失时，第 3 节读数记“未算出”。
3. **时限**：第 3 节阶段有自己的时限 `S07_TIMEOUT_S` = 3600 s（`:48`；依据：241 上 G_direct 恒等组的第 3 节在负载 17–65 下用 198 s，约 18 倍），到时由计时器中断，记 `failed_stage = timeout`；`--s07-timeout-s` 只供测试缩短，驱动不传。
4. **驱动对各种结束方式的判定**（`driver_planted.py` 未改；`finish` 第 383–398 行）：组进程退出后，`DONE.json` 在则按它判 `complete`（或拟合不完整），不看进程退出码与标准错误；所以第 3 节阶段的抛错、载入或写出失败、写到一半、超时（进程正常退出，rc 为 05 的 rc），以及进程在第 3 节阶段被 SIGKILL 或因内存不足被杀（退出码非 0，标准错误含 “out of memory”），驱动都记 `complete`、不新开尝试、不停链，05 的输出不变。只有在没有 `DONE.json` 时，标准错误里的内存不足字样才使驱动停链（05 阶段的内存不足，与 r3 相同）。并排配置与计时不变：第 3 节阶段仍在组进程之内，组进程退出才释放并排名额（与 r3 相同，重负载下多约 3 分钟，见补充 07 演练）。
   - 证据：P28（载入、计算、超时、内存不足四种在本机按期望通过；写出与写到一半两种在 2 s 时限下先到时限、记为 timeout——检查写错，见交付说明；以默认时限的诊断 `tools/diag_p28_write_partial.py` 输出 `records/diag_p28_write_partial_run1.out`：两种都记 `failed_stage = write`，05 输出除 `CONFIG.json` 的 `test_inject` 与 `MANIFEST.json` 中 `CONFIG.json` 一行外逐字节相同）；P29（驱动下第 3 节阶段 SIGKILL：组记 complete、一次尝试、无停链，读数文件缺失）。
   - 真实运行里第 3 节未算出时：05 的读数（恒等核对、真实对零档）照常可用；第 3 节读数记“未算出”并附状态记录；补算须再读一次真实表，属新的真实读取，由审查方与负责人裁定，执行方不自行重跑。
5. **丢掉的个数的分母**：相邻窗口对、录制、车日分别相对评估窗口的全部相邻窗口对、全部录制、全部车日（`supp07.py:225` `units`，由 `Dev` 读出），并另报这三个总数（P30）。
6. **07 摘要不手写**：解锁新键 `addendum07_sha256`（`run_planted.py:43`），与包内副本 `inputs/addendum07_bound.md`（`:47`）的 SHA-256 核对（`:107`），缺或不符在读任何标签数组之前拒绝（P31，数组删去时同样拒绝）；读数文件记下解锁里的值与来源（`:112` `addendum07_binding`）。合成表不查解锁，记包内副本的 SHA 并写明是测试值。**当前副本是测试值**（ece1c6bb…，内容写明“不是冻结版 07”）；冻结时须换成冻结版 07 的确切字节，并重打包、重记本记录。
7. **第 7 项尺度处处为 0**：各系统与三系统平均都写 `undefined`，不报数（`supp07.py:323`；P32）。

### 真实运行的前提（在上文第 2 条之上补一键）

- 解锁文件另须有 `addendum07_sha256` = 冻结版 07 的 SHA-256，且等于包内 `inputs/addendum07_bound.md` 的 SHA-256（冻结时把该文件换成冻结版 07）。缺这一键或不符，派生入口在读任何标签之前拒绝。
- `tests/test_cl739_r2.py` 的 P01、P11 用旧解锁（无此键），在 r4 下按设计被拒绝；新格式的逐项拒绝见 `tests/test_cl739_supp08_r2.py` 的 P31。

## 补充 09（r5 新增）：07 阶段的时限由独立进程执行

行号指 r5 字节：`run_planted.py` 439c69eb…、`s07_watchdog.py` deeaf577…。证据列指 `tests/test_cl739_supp09_r3_fix1.py` 的检查：

- 241 第二次运行：取回 `fetch_r5b/`，#3231 起跑，#3237 取回，30 项全部通过。
- 241 第一次运行：`fetch_r5/`，#3223、#3230。它暴露了下面第 3 条与 E 条修正的两处问题。
- 本机：`records/local_tests_supp09r3_run3.out`，30 项通过，P33 因只适用于 posix 而跳过。

1. **实际结构（第 1 条）**。
   - 05 的全部输出、`DONE.json`（`:433`）与 `MANIFEST.json`（`:441`）仍先写出，与 r4 相同。
   - 第 3 节阶段（`:452` 调用、`:487` 起）开始时，组进程起一个独立的看门狗进程（`:509` `start_watchdog`，`:460`），也就是 `python -I -B cl162/s07_watchdog.py 组进程号 最终文件 时限`，并通过管道交给它失败记录的模板。
   - 07 的计算仍在组进程里，读数与 r4 逐值相同。
   - 阶段自己结束时（完成或记下失败），组进程写 `done` 并等看门狗退出（`:548`、`:564` `stop_watchdog`）。
   - final2 到时限时，后台线程尝试写完整临时记录并以硬链接发布。主线程最多等 15 s 即向组进程发 SIGKILL（Windows 使用 TerminateProcess），写入报错或阻塞都不妨碍发送。随后最多等 30 s 观察管道关闭；已确认关闭且已成功发布自己的记录时，核对归属并原子更新 watchdog_parent_gone。
   - 屏蔽可捕获信号不影响 SIGKILL。若组进程处于不可中断 I/O，SIGKILL 要等那次 I/O 返回才生效。写不出记录时按 07 第 3 节第 9 项记读数缺失。
   - DONE.json、MANIFEST.json 分别在同目录写完临时文件后原子替换。清单列入先发布的 DONE.json；两次发布之间退出会留下有效 DONE.json 而缺清单，须据文件存在性标出。
   - 看门狗以 `os._exit` 退出（`:122`）。理由：它的读管道线程可能还停在 `readline` 上，正常的解释器退出这时会在标准错误打印 “Fatal Python error … could not acquire lock for <stdin>”（本机 200 次里出现 27 次，`records/diag_watchdog_stderr_run1.out`；改后 400 次、200 次都为 0）。
   - 证据：P33，241 上按真实链方式起的进程，SIGINT 被忽略：
     - r5 的 `sigblock` 在 `section 3 start` 后 2.14 s 结束，`hang` 在 3.05 s 结束，rc −9，阶段 timeout，`DONE.json` 在。
     - 必须失败的两例都没有在 32 s 内结束：r4 树的 `hang`，以及主进程 `setitimer` + SIGALRM 处理器包着同一段屏蔽信号的忙循环。
   - final2 的证据（补充 12 第二次构建，241，取回 `v1_3_final2/attempt2/fetch_final2/`；下面的数由 `supp13/tools/make_record_r3.py` 从其中的 `tests_supp11.log` 与 `faults.log` 读出）：
     - P33：`hang` 在 `section 3 start` 后 2.24 s 结束，`sigblock` 在 3.26 s 结束（界限 32.0 s），rc −9 / −9，阶段 timeout / timeout，`DONE.json` 都在（True / True）。
     - 看门狗写记录报错与写记录阻塞两种注入（都在屏蔽信号的忙循环下）：final2（`s12_final2b/code`）分别在 2.04 s、16.98 s 结束，rc −9 / −9；最终包（`code_final`）两种都没有在 32.0 s 内结束（日志记 elapsed None，rc −9 / −9），必须失败照旧失败。
     - 两份文件发布中断（写出第一个字节后 SIGKILL）：final2 在 `DONE.json` 处中断时目标文件不可见（visible False），驱动判 engineering_failure（rc −9）；在 `MANIFEST.json` 处中断时目标文件不可见（visible False），驱动判 complete（rc −9）。最终包两处中断后目标文件都可见（visible True / True）。故障套件 2 项，结果 OK。
2. **超时与其他失败一样记录（第 2 条）**。
   - 记录写在读数文件 `supp07_readings.json` 里：`status = failed`，`failed_stage = timeout`，`error_type = Timeout`，另有 `elapsed_s`、`timeout_s`、`watchdog_parent_gone` 和 `written_by = s07_watchdog`。按 07 v0.17 第 3 节第 9 项，第 3 节读数记“未算出”。
   - 组进程的退出码是被结束的退出码（posix 上 −9），不再是 05 的 rc。驱动不看退出码：`DONE.json` 在，就记 complete、不新开尝试、不停链（`driver_planted.py` 未改）。
   - 证据：P28R 七种注入（241：load、compute、write、write、timeout、timeout，oom 时读数文件缺失），05 差异都为空，驱动都判 complete、不停链、一次尝试；必须失败两例照预期失败。
3. **r5 的正常存储回归证据；final2 只在有界等待内尽力发布**。
   - 这是 241 第一次运行时 P33 暴露的问题：当时看门狗在结束进程之后才写记录，比组进程退出晚 0.061 s（241 诊断 #3226，`tools/diag_p33_record_timing.py`）。
   - 改为先写记录、再结束进程，检查未改。第二次运行 P33 通过。
4. **内存不足（第 4 条）**。
   - 07 计算在组进程里，所以它的标准错误（含内存不足的文字）照旧写进该组这次尝试的 `stderr.log`。看门狗继承同一个标准错误，它只写一行带 `[cl739] ` 前缀的超时说明。
   - 驱动的判定与 r4 相同：`DONE.json` 在时不看标准错误，记 complete、不重跑、不停链；只有 05 阶段（没有 `DONE.json`）的内存不足才停链。05 判据不变。
   - 证据：P28R.oom（241 上 rc −9，读数文件缺失，驱动 complete），P28R 的必须失败例（删掉 `DONE.json` 后同样的标准错误使驱动停链），P29（驱动下 SIGKILL）。
5. **正常情形不变（第 3 条）**。
   - 241 恒等组 `s09_r5b_P`、`s09_r5b_G`（`syn_noise`，真实对象 ID）：05 输出与 r2 的 `s07_r2_*` 为 `RESULT=SAME`（17 个文件逐字节相同，只多读数文件）；读数与 r4 的 `s08_r4_*` 比，`differing_paths = 0`。
   - 本机与 241 的 P27（对 r2）、P34（对 r4，逐字节）都通过。
   - 运行结束时 241 上没有残留的看门狗进程（`watchdog_processes_left 0`）。
6. **时限依据**：`S07_TIMEOUT_S` = 3600 s（`:48`）。第 3 节时长，每个都是同一次运行标准错误里两行标记的累计时间之差，由 `tools/s3_durations.py` 从原始标准错误读出（`records/s3_durations_run1.out`）。r4、r5 取 `section 3 start` → `section 3 complete`；补充 07 的 r3 没有这两行，阶段夹在 `report written` → `supp07 readings written` 之间，取这两行（原始输出 `rehearsal_r3_fetch/runs/chain_r3/groups/…/try01/stderr.log`）。G_direct 恒等组：198.4 s（补充 07，演练链）、213.6 s（补充 08，`s08_r4_G`）、214.5 s 与 178.2 s（补充 09 两次运行，`s09_r5_G`、`s09_r5b_G`）。P_del 恒等组：25.2 s、24.3 s、24.8 s、33.3 s（同上各次）。3600 s 约为最大实测值 214.5 s 的 16.8 倍。`--s07-timeout-s` 只供测试缩短，驱动不传。
   - **勘误（补充 10）**：`run_planted.py:48` 的时限注释写的“538 s (supp 08 …)”与“~6.7x the larger”是按进程启动以来的累计时间算的，不是第 3 节时长（应为 213.6 s；3600 s 约为最大实测值的 16.8 倍）。该注释已在最终部署包里改正（`run_planted.py` 第 48 行；语法树相等的证明见 `records/check_final_package_run1.out`）。
7. **注入只对合成表开放**：`--test-inject s07:<load|compute|write|partial|hang|sigblock|sleep|oom>`（`:456`、`:519`）。真实表上拒绝（`run_planted.py` 的合成检查与 r4 相同）。
8. **241 运行环境**：解释器 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，Python 3.10.22（conda-forge，GCC 14.4.0；#3220）。
