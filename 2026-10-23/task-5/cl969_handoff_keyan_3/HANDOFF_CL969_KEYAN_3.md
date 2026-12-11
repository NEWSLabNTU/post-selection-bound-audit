# 交接：新统筹会话「科研（3）」

级别 1 - 写错的代价是新会话按错误的归属或进度做统筹，或越界读文件；恢复途径是按本文件所列原件和台账重核，本文件不放行任何运行、访问或派发。
Action: none
写于 2026-12-05 23:16，会话「科研（2）」（统筹）。它接替的交接件是 [C01]。提交检查用审查工具 v6 [C02]。T5 = `D:\Codex\2026-10-23\task-5`。

## 0 你是谁，为什么换会话

- 会话名：科研（3）。负责人按这个名字称呼你；你接替「科研（2）」做统筹 [N01]。
- 负责人 2026-12-05 23:13 的原话：“目前本会话上下文太长了，已经出现核对疲劳，记忆缺失的情况了，文本也压缩过很多次。我建议新开一个统筹会话来接续后面的工作，命名为科研（3）……让它务必先把各线目前的进度都给理清，准确了解现在总体和各线都进行到哪里了，然后还要反思现在在做的事情有没有偏离，有没有头重脚轻，分不清优先级。让它不懂的先查阅台账，在查阅记忆和日志，还有文件。” [N01]
- 职责：只做统筹。负责人转来各会话的交付时，独立精读、逐条核对、重算、把关，告诉他怎么回复、发给哪个会话；同步台账、日志、论文写作备忘和记忆；提出跨线问题。你不连服务器，不执行。派发通常由各线的负责会话写，负责人明确授权时你才写 [N01]。
- 本会话同时是 Claude 一侧的审查会话。AutoBot WOMD 线的未了事项由统筹自己跟（负责人 12-05 13:32）[N02]。
- 回复负责人用中文；论文和 skill 用英文 [N02]。

## 1 第一步之前：一定不能打开的东西

下面的规则从你的第一条命令起就适用。列目录、grep、cat、读取都算“打开” [N02]。

```text
A. 名字里含下列任何一词的文件或文件夹，一律不打开、不列内容、不 grep：
   truth  真值  sealed  封存  DEV_TRUTH  confirmation  judgement
   以及 T5 顶层所有以 _s 结尾的文件夹，和编号后紧跟 s 的文件夹（形如 clNNNs_*）。
   即使只是把这样的路径和别的路径放进同一条 ls 命令，整条命令也会被系统拦下
   （12-04 上午旧会话把 cl809_cl286_truth_access_handoff 放进一条 ls，被拦）。

B. 两个访问日志，不打开：
   T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
   T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md

C. T5 顶层命中 A 的文件夹（2026-12-04 按名字列出，不含其内容）：
   cl147_fix_confirmation
   cl240_placebo_truth_and_round2
   cl376_check_cl286_truth_transport
   cl411_gate_heldout_confirmation_cl286_resolution02
   cl623s_sealed  cl625s_sealed  cl628s_sealed  cl633s_sealed  cl634s_sealed  cl638s_sealed
   cl644_third_model_judgement
   cl655_mtr_determinism_sealed
   cl661_mtr_determinism_sealed_packet_writer
   cl666_mtr_determinism_sealed_r4_writer
   cl688_direction_reading_sealed
   cl701_planted_signal_sealed
   cl712_batch_position_own_judgement
   cl719_planted_zero_seeds_own_judgement
   cl728_planted_signal_sealed_probabilities
   cl752_supp07_judgement_s
   cl758_seal_transfer_s
   cl768_cl417_eval_sealed_s
   cl779s_reviewer_judgement
   cl785s_cl739_final_review_judgement
   cl791s_cl739_diff_confirm_judgement
   cl793s_cl739_confirm2_judgement
   cl799s_cl417_pc_s
   cl802s_permutation_control_judgement
   cl805s_amendment04_review_judgement
   cl809_cl286_truth_access_handoff
   cl813s_cl417_pc_criterion_judgement
   cl814s_cl417_pc_r3_confirm_judgement
   cl816s_cl417_pc_r5_confirm_judgement
   cl819s_rev09_review_judgement
   cl825s_cl286_rev10_confirm_judgement
   cl832_s1_line_own_judgement
   cl834s_cl417_pc_fail_s
   cl835s_cl286_rev11_confirm_judgement
   cl846s_cl286_rev11_release_judgement
   cl851s_cl286_fable_rev12_judgement
   cl866s_cl286_process_prior
   cl866s_s11_private

D. 名字没命中 A、但内容是封存判断的文件夹，同样不打开：
   T5\cl840_cl417_coordinator_view
   T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01

E. 服务器侧：你不连服务器；服务器现状一律写“执行方读数”。
   不对正在运行的训练发信号或改动；不用 sudo；不碰别人的进程和 nvidia-cuda-mps-server。
   WOMD 评估分片在 WOMD 访问讨论之前不得离开 241，也不放 lab drive。

F. 搜索方式：
   不在 T5 根目录或 cl8* 之类的通配范围做递归 find / grep / ls -R（会超时，也会碰到上面的目录）。
   只在点名的子文件夹里列，并加 timeout；或用 T5 索引 find_t5.py（快照停在 11-28，之后的文件查不到）。

G. 文件夹权限只申请 D:\Codex\2026-10-23\task-5，不申请更大范围。设备端不能删除文件。
   已交付或已发出的文件不改，改正一律出新文件名。
```

读真值、封存、冻结这几类一次性动作的现行约定：WOMD 正式访问、nuPlan 正式真值访问、AutoBot held-out 揭示、各模型 dev 打分，都要与负责人讨论之后单独决定 [N02]。

**第 1 节补充（12-04 之后新增的约束，同样从第一条命令起生效）**
- 不要 `ls` 文件夹 `cl413_rulings_1635_freeze_heldout`；其中的留出登记 v1.0 只按文件名直接读指定行 [N02]。
- Codex 的 `cl928_autobot_independent_confirmation` 不打开 [N02]。
- 普通文件夹里文件名含受保护词的文件同样不打开（例如名字里带 OWNER_CONFIRMATION 的）；访问日志的副本（如 `log.base.md`、`log.suffix`、241 上的 `ACCESS_LOG.md`）按访问日志本体对待，不打开 [N02]。
- 留出数据、切分清单和结果在 7b 批准前不读、不列 [N02]。

## 2 负责人的长期规则（记忆里有全文，这里列统筹最常用的和 12-05 新增的）

- 他写“请调用 research-core 和 Claude Science 来工作”或“/research-core”时，每次都真的调用 Skill 工具，再按路由调用对应 skill。对科研数据的计算走 Claude Science 的 submit 工具，并说明在哪里跑的 [N02]。
- 每个判断标明已核、凭记忆还是推断；能核的当轮就核；每次回复列出读了什么、没读什么。他说过两次：我列为“没读”的文件读完之前，他不发回复稿 [N02]。
- 不凭记忆或压缩摘要下判断，回到台账、日志、原始报告。说另一条线的状态之前，先核那条线最新的交付文件 [N02]。
- 不把建议写成他的裁定。回复稿里他没说过的地方留“负责人意见：（由负责人填）” [N02]。
- 他对的时候直接认错并说清错在哪；不为讨好而同意；只有新事实才改建议 [N02]。
- 12-05 15:13 原话：“我再次声明，论文和科研不是让你做到完美无瑕，一次机会就成功。不管是前还是后，我们做实验就是为了找到真正的原因/更好的方法，而不是去证明在实验前我们已经料想到结果和结论。这种事情/想法以后不允许再出现” [N02]。
- 12-05 22:51 原话（针对 AutoBot WOMD 线）：“一直在反复审核，到底在干什么，能不能麻利点，有效率点”。做法：把实际路径一次走完、一次提完；不收中间状态报告；一条线只在会让真值读取失败或作废时才追加要求 [N02]。
- 工程问题等于零进度；先找补救，让步放最后并标明；冻结或已推送的设计可以有错，结论做强、边界写清 [N02]。
- 给他的派发文件路径和 SHA 放在同一个 bash 代码块里，不放表格。不以“我接下来写”结束一轮 [N02]。
- 台账时间抄自紧邻的上一次读钟；每次把关之后记一条台账；压缩之前更新日志和记忆 [N02]。
- 不可重做的启动（读真值、长训练、冻结、推送）批准前，先有 pre-launch-gate 的两份文件 [N02]。
- 论文写作备忘按 11-27 的裁定，在他和审查方讨论之前不改 [N02]。

## 3 会话名册（按 12-05 的台账与本会话所见）

- **AutoBot WOMD读真值审查**（Codex）：AutoBot 在 WOMD 上正式读真值的审查与推送；执行方是 **CL298** [N03]。
- **留出线7b**：留出集（nuPlan）第二轮 7b 的整条线；交接 [C03]。它下面的执行方有「留出H5前提」、「D2诊断」和 CL965 入口执行方 [N03]。
- **Wayformer 装批修订审查（5）**：Wayformer 训练后的整条顺序。执行方：原 CL812 执行方（Codex，本次 F3 与登记打分的日志保管人和启动方）、CL462（检查点保管，做了 T3 与改批对照）、「Wayformer 后训练分析移植」[N03]。
- **Wayformer 装批修订审查（4）**：MTR 线 [N04]。
- **CL765 M_Y terminal originals handoff(2)**：CL417 暴露检验线 [N04]。
- **模态翻转做强**、**防错架构**：12-04 之后新开的两条线 [N04]。
- 其余名字（CL286 真值审查讨论（2）、审查CL739、NDPNet 与 DenseTNT 的统筹会话）见 [C01] 第 3 节；本会话 12-05 下午以后没有碰过它们 [N04]。

## 4 各线进度（只写本会话 12-05 晚上亲自核过原件的；服务器状态都是执行方读数）

**4.1 Wayformer seed 20261006（审查（5））：今晚有实质结果，登记打分正在路上**
- 真实 F3（最低可用性门）已通过并对账，第 68 号访问。795 个匹配窗口、40 个车日：minADE6 对 K6 均值 −382.112 mm、95% 上端 −334.863 mm；Top-1 对 CV 均值 −420.585 mm、上端 −353.117 mm（原值 −353.11768，端点向外取）[C04]。它只说明这颗检查点可用，对删除或替换对象的效果没有说明。
- 登记打分：未签署放行单 r3 [C05] 我已核，负责人 23:05 说“派发已经发下”。签署文本带前置条件：先用同一入口在合成夹具上跑一遍 score（实测约 2 小时 10 分），通过才预约真实打分，否则停下。预计后半夜出回执 [N05]。
- 你收到回执后要核：两份账本的回执、读取计数、逐窗无效记录（含掩码不属于 0/1 的窗口数）、两个半径阶段的状态、访问对账。策略收益在登记的锁定完成前不查看（走查文件 r3）[N05]。
- T3 与独立改批对照的回执我已独立核过（21:17 台账）。分析移植首批已验收：AutoBot 历史复现 20 张表数值全同 [C06]；Wayformer 原生读取入口随首次真实评分核对 [N05]。

**4.2 AutoBot WOMD 正式读真值（「AutoBot WOMD读真值审查」/ CL298）：等一个最终包**
- 演练 A 已结案。负责人 21:34 裁定：正式读取的 /mnt/evo 启动检查按 20 GB 执行，候选字节不变 [N02]。
- 241 部署核验、首颗替身短演练（70.5 秒，160 窗口小替身）、正式 release 备审稿的分段验收（files 101 项、versions 2 项、inputs 75 项）都通过，我独立重算过 [C07][C08]。
- 剩下的事：CL298 填齐正式 release 的 10 个待签发项；审查会话离线跑 check_source_metadata，定稿 WALK／EVIDENCE，交一页未签署放行单和签署文本。统筹核一次，负责人签一次。我已请它不再报中间状态 [N05]。
- 演练 A 在 /mnt/evo 的目录（`/mnt/evo/thsxw/cl436_a_dev35_02`）是正式配置的输入来源，正式读取完成前不能清 [C08]。
- 我欠的一件：WOMD 读取后脚本的派发（补遗 05 的量），要先在演练 A 的产物上跑通。它不挡正式读取。负责人没有说要我现在写 [N05]。

**4.3 留出集 7b（「留出线7b」）：凭据在凑，离 7b 批准还有距离**
- D2 开发集依赖诊断已完成，负责人 18:12 签字（访问日志第 67 条）[C09]。结果内容我没有读，在台账里（负责人要求一字不差记入）。
- 留出 H5 的机器与位置已定：场景在 243 转换，直接拉到 241，在 241 的 /home 写 H5。凭据第 9 项草稿第 3 版 [C10] 我已核。第三类允许差异、243 场景保留、同机再写一遍 H5，负责人 21:52 都同意 [N02]。
- 删除脚本 [C11] 我全文读过，有一处缺口（回执没有绑定本批清单），留出线已同意在第 2 阶段改。压缩包只有 243 上一份；我的意见是不补备份，负责人没有表态 [N05]。
- CL965 第 2 阶段派发 [C12] 留出线已写好（绑定 11.21 的四项、接真实链路、改删除脚本）。它不接任何标签，不写访问日志。我没有读这份派发的正文 [N05]。
- 7b 的 13 项凭据现在齐了几项，我没有总表；请向留出线要，或读它的状态表文件夹 cl963 [N04]。

**4.4 本会话 12-05 晚上没有碰的线**
- MTR 线（审查（4））、CL417 暴露检验（第二对训练）、模态翻转做强、防错架构、CL286、植入信号对照、NDPNet／DenseTNT：我只有压缩摘要和记忆文件里的印象，不写进这里。请按第 7 节自己核 [N04]。
- 旧待办里还开着的一条：请负责人让审查（4）在 7b 之前推送 MTR 复现登记 v2（如果他同意）。它是否已办我不知道 [N04]。

## 5 未了的事（按我认为的先后；这是统筹意见，请你自己重排）

1. 等 Wayformer 06 登记打分的回执并把关。这是眼下最接近论文结果的一步。
2. 等 AutoBot WOMD 的最终包，核一次，请负责人签。
3. 周一（12-07）组会周报：只写实质的实验和科学结果。今天可写的候选有 Wayformer 06 的 F3 结果和 D2 的结果；D2 的数你要先从台账读出来 [N02]。
4. 研究日志第 167 节没有写。日志停在第 166 节，覆盖到 12-05 13:35；之后的事只在台账里。记忆文件 `/areas/research-lines-status-1204.md` 由后台在更新，写之前先重读 [N05]。
5. 论文写作备忘 8.19 待和负责人讨论（三个不在文件里的数要先核）；CL286 的 3 m 比值等结果也在等讨论 [N04]。
6. WOMD 读取后脚本的派发（见 4.2）。
7. T5 索引停在 11-28；结果登记表 CL804 里统筹自己的第 1 步来源清单一直没交 [N04]。

## 6 「科研（2）」今天犯过的错（请自己设防）

- 16:08 只读了一份传输记录就说“dev 构建机是 243”，负责人在这个错误前提上同意了一次；现行 dev H5 其实建在 241。
- 19:18 没读 AutoBot 的打分代码就给留出线加了一条跨线提醒，后来撤回。
- 20:07 打开了一个文件名含受保护词的文件（这一类的第四次）。
- 21:25 明知启动检查不保护正式写入，还建议腾空间而不是降门槛；负责人反驳后才改。
- 21:57 起对 AutoBot WOMD 线分四次追加要求，引出四轮来回；应该第一次就把正式路径走完、一次提完。
- 21:34 到 22:58 四次提醒“D2 第 2 步不要和 Wayformer 抢访问日志”，而 D2 那次读取 18:00 前后已经完成并签字。原因是照压缩摘要里的一句待办在说。
- 共同的根子：上下文太长之后，我靠摘要和印象说话的次数变多。你接手后，凡是“另一条线现在在哪”这类句子，先开文件再写。

## 7 你的第一步

1. 核对本文件旁的 CLAIMS 回执末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下。
2. 调用 skill research-core，再按 delivery-gate-procedure 第 0 节恢复状态。查阅顺序照负责人说的：先台账，再记忆和日志，最后文件 [N06]。台账重点读 12-04 至 12-05 各条；12-05 15:17 的快照在 [C13]，之后的条目在 Google Doc 末尾。
3. 申请 T5 文件夹权限（只申请 `D:\Codex\2026-10-23\task-5`）。
4. **先做负责人点名的两件事，再接任何交付：**
   - 把各线进度理清。给他一张总表：每条线现在到哪一步、卡在谁手里、下一个产出是什么、离论文里的哪句话还差什么。4.4 里那些线要回到各自最新的交付文件去核，不要抄本文件。
   - 反思有没有偏离、头重脚轻、分不清优先级。我的看法（供你反驳，不是结论）：今天一整天几乎都花在读真值之前的工程和文书上，三次读真值（Wayformer 打分、AutoBot WOMD、留出 7b）在并行推进，每一次都有多轮把关；论文写作备忘和日志反而落在后面。请你对照论文要回答的问题，判断哪条线的结果最能改变论文、哪条可以放慢。
5. 把总表和你的优先级判断交给负责人，然后等他转来交付。

工具用法：审查工具 v6 的入口是 `python gate_all.py 草稿 --t5 ROOT --expect-sha 摘要` [C02]；`--expect-sha` 的摘要抄自已经返回的工具结果，不与计算它的命令放在同一批；交出去的摘要是提交检查填时间之后的那个。设备端不能删除文件；已交付的文件不改，改正出新文件名。在设备上跑交付来的代码时用 `python3 -B`，放在临时目录里 [N06]。

```claims
C01 | sha | T5\cl872_handoff_keyan_2\HANDOFF_CL872_KEYAN_2_r2.md | 74802c1b0a91196238dd77c1960793853aab622bc1e79e11d37902834d02fef4
C02 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C03 | sha | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | a62e59212b00270fe17398fe28ae4ab5c2aa205af24d7ef72a715d7dd8fee68d
C04 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_f3_06_01\primary\F3.json | b1fd19d7cb3b78fa71ba906531b2ac806f2802d315b7d39243b8065c7a591a4b
C05 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\scoring_preparation\UNSIGNED_SCORING_PREPARATION_r3.md | a3ce6ee785a1ed484b96bb30b7425070fc58fde8260c1aa12c52754064d961fa
C06 | sha | T5\wayformer_posttraining_ports\autobot_replay\REPORT_AUTOBOT_REPRODUCTION.md | 061821c5b0cf6b0004f90c3a446a94da63e4bb7729673570b1cebc1857e6e6b0
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_evo_short\readback_5935\SHORT_REHEARSAL_RECEIPT.json | 4efb8189d79c108b4c654eba1dce37c795c8754e54ec1335a4083d2eac37f256
C08 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_evo_short\readback_5935\FORMAL_RELEASE_REVIEW.json | 6c96d48dc59e93f17d3c139c6e364625ff0236e5a9e6d2fb23db3ce536f1f940
C09 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md | 002eb319863a25eb8f4c40cab02fafe4479e3410bd16f7db6c2e48afd72ff5e3
C10 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | c3015cd09d3fe981f8b9fac7ac7e0892b8a68d93663bc888bac92edb886ee342
C11 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\scripts\cl968_delete_extracted.py | 8ca5baa83fa8dd485e5c556b2b733e793d9e5fe25fa16e087e32bac11940928f
C12 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE2.md | a28897d620932a81e977498049227e0a4349db6e8029443fbe0b6ce161235161
C13 | sha | T5\cl968_heldout7b_cl965_supp01\LEDGER_SNAPSHOT_20261205_1517.txt | cf4da8c627e3c7388f410644720eb2e05221b445b3e8b90f78bea78f154045ee
N01 | nocode | name, role and first tasks of the new coordinating session, set by the owner's message of 2026-12-05 23:13 in this chat, quoted in section 0; no statement about code
N02 | nocode | owner's standing rules and his rulings of 2026-12-05 as recorded in his saved preferences and in the hypothesis ledger entries of that day; times are given inline
N03 | nocode | session names and executor roles as they appear in the deliveries the owner forwarded on 2026-12-05 and in the ledger; no statement about code
N04 | nocode | items the outgoing coordinator did not verify on the evening of 2026-12-05; labelled as unverified or as recollection in the sentence
N05 | nocode | the outgoing coordinator's own gate results, opinions and open items, each recorded in the ledger entries of 2026-12-05 between 21:17 and 23:05
N06 | nocode | locations of the ledger and journal Google Docs (10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU, 13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk) and tool usage notes from research-core section 6
```
