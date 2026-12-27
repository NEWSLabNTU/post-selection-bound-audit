# Wayformer nuPlan 241 构建与比较父入口 r2

Tier 3 - 把参照收讫或封存误作构建票会造成提前访问。仅供合案，禁止据此执行。〔[C01][C02][C04]〕
Action: none

SUPERSEDED-OK verify_pair.py 保留原夹具对 dict 调用的解析失败。有效核对程序用 verify_pair_r2.py。〔[C24][C25][C32]〕

## 已交与待批

原 3 岗首轮核验授权限原 MANIFEST 和 33 件。原 241 的 #10444 退出 0，主线终收与实封对象内的完成号、根身份及原锁、收讫、完成摘要都相符。采用 2026-12-22T12:17:35.584047+08:00 的既有分析封存，未重作。没有构建、比较或接标签授权。〔[C01][C02][C03][C04][C05][C06][C07][C08][C09][C22][C23]〕

本次 PC 核对 241 的 54 件代码、142 的 24 件代码与 5 件管理文件。21 件同名代码逐字相同。三颗 peer.models 与原前向绑定一致。241 的管理文件是 authority/models.review.json。原共同清单保留 UNBOUND。现场环境、受托外层、SSH、142 自身依赖与实物未核。〔[C13][C14][C15][C16][C17][C18][C19][C20][C21][C24][C25]〕

## 原岗调用和边界

由原受托外层在独占时段先核主线原签、角色、独立日志、差异审核、报价与许可有效期、撤回和既往在途情况。须先认证单阶段 order 的确切摘要，拒绝以传入参数自证。只有原端确认同号保管连续且第 13 项、三颗和分析版本仍一致，才可进入。下列是受托进程内的调用约定，不提供自签命令或阶段票。〔[C01][C04][C10][C11][C12][C27][C28]〕

- 根为 /home/thsxw/wf_nuplan_7b_241_a01。原 UID 1000090、0700、设备 2065，根与 custody_before 的 inode 分别为 34294090 和 34294091。仅核这两处身份和子目录 STOP 是否存在，拒绝换根、重建或读保管内容。部署另批，沿 root/code、config、writer 的原 64 件，不夹带父代码。根下另置 parent241.py、first_service241.py、trust241.py、COLD.tsv、RECIPE.json、inventory.json。authority 另置原正本 item13.md、管理文件和各阶段同名许可文件。部署前后须核来源、无影子、权限及字节。〔[C04][C05][C10][C11][C12][C13][C14][C15][C17][C26]〕
- 由原受托外层核 [C10] 原字节后，241 新鲜单线程进程按绝对路径加载，保留真实 __file__。原解释器 -I -B，原 tmux，禁用优化、隐藏 CUDA、禁 core。调用 parent241.run_once(authenticated_order, verified_sha256=独立认证的原摘要, accepted_bytes=原终收字节)。两个 bytes 参数分别为原阶段指令 JSON 与 [C05]。外层承担验签、时限、真实主机与全树、角色校验、私域边界、现场 S05 记账和异常保全，不能只凭布尔字段放行。〔[C05][C10][C11][C12][C16][C26]〕
- 完整阶段指令按以下字段交。phase 为 build 或 compare，issue 为阶段独号，attempt 为 1，root 为上列同根，truth_join 为 false。owner、signed_at 与阶段许可一致。not_before_ns 含下界，expires_ns 不含上界，按受理及核销时点复核。grant_sha256 指外部阶段批复，review_sha256、log_sha256 指独审和原登记。parent_sha256、entry_sha256 分别取 [C10]、[C12]。inventory、permit 取已签双机总表和当段许可原 SHA。〔[C10][C11][C12][C26]〕
- item13_sha256 取 [C01]，accepted 与 custody_chain_sha256 取 [C05]，analysis 取 [C04] 的 analysis，analysis_seal_sha256 取 [C04] 全文，analysis_sealed_ns 为 1797913055584047000。exclusive_continuity、precheck_before_authorization 由外层核原证后方可确认。models、selected_csv、input_roots 与 241 配置完全相同。s05_sha256 指获准记账文件，s05_limit_bytes、required_free_bytes、required_inodes 各为经核正整数。〔[C01][C04][C05][C10][C11][C15][C18]〕
- build 的 permit.prior 为空映射。compare 须另批，order 加 build_exit_sha256 和 build_done_sha256，分别指原父层 exit 文件及阶段 done 文件，permit.prior.build 指后者。许可另含 scope、inventory_sha256、item13_sha256、phase、owner、signed_at、attempt、truth_join 与上述空间及 inode 门槛。比较须核同表、同预算上限、独号、真实成功、无 hold 或 STOP。构建不能自动接比较。〔[C10][C12][C26][C27]〕

## 实际先后与资源

1. 在同根 authority 目录独占锁内，先核前序和旧号、程序与行政元数据、时间及剩余空间，排他写 first241.阶段.submit.json。私有子进程经 First241 二次核时限、同根与空间，独占写 spent，调用冻结 trust241 和 phase。确认输入由原程序在阶段 access 后按原范围接入。〔[C10][C11][C12][C26]〕
2. access 与 done 只在原域核对。pending 仅留待收。父层 waitpid 得子进程真实退出 0，并核原身份、无停止、两摘要与原核销相符后，才可落 exit。父层自身的退出、原命令与对账仍须原受托方独立收齐。仅给获准行政身份和摘要。异常、重复、缺失、信号、断链和不明均保留原号并停止，不自动重试。〔[C10][C11][C12][C23]〕
3. 主线需确定 S05 归属、原记账凭据和确切限额。总表 241 的 accepted_storage_contract 应为 owner-approved-s05-accounting。writer_static.limit_bytes、阶段上限与原 S14 逻辑量、H5、预留量取同值，另核 512 MiB 辅助约束。按各段实际并存、临时量、未兑现承诺和 inode 核增量，已占不重扣。首次安装和开段分别实核，原空间快照及容量估计不能直接填作额度。需现场核原 166 包与 796 件含 E 七件，按 [C29] 点名，当前未取。〔[C10][C12][C13][C15][C16][C27][C29][C30]〕

## 证据范围

首轮 PC 夹具在模拟 POSIX 路径前误用了 Windows 路径，已保留并修正。另一次夹具对 PIN142 的 dict 调用误用字面量解析，已保留并修正。有效核对使用 PC 管理原证与内存替身，覆盖两个阶段的接线、16 个拒绝项和双机静态清单假预算入场。未调用真实 fork、现场锁、签发、远端服务、构建、比较或研究读取。无可执行授权或真实预算。〔[C22][C23][C24][C25][C31][C32]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C02 | sha | T5\cl_mainline_operations_20261222\WF7B241_OWN33_A01_r6.md | 691be05e06114040dfe5af1960aaf68fe0e0aae10293b010baf0a0be018b67b8
C03 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_OWN33_A01_r6.txt | 41cec690813b07144c51cd43cc6ccf4ffa8560582545a743c248f46e8c98832f
C04 | sha | T5\cl_mainline_operations_20261222\WF7B_PREINPUT_SEAL_20261222.json | ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761
C05 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\issue_WF7B241_OWN33_A01\accepted.json | 06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697
C06 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\issue_WF7B241_OWN33_A01\accept.reserved | 27d97675c02f11d59703d3c454ed6948b0c1236a5aae6fffef9793d185c29524
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10444_10.4.42.241\meta.json | 1b96ce9e4fd805ff5fd510be6c42ee6bdce56a7056dac59a1d7914c2148a733a
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10444_10.4.42.241\stdout.txt | bdcb69ddcc5059f1b7fdd7b1fd69bdf990f78bec114c272cbe98cadf314c70d0
C09 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\issue_WF7B241_OWN33_A01\request.sh | 331364071d2c8caa1f85127aa115ccd916120788c71ee93c81035dabd1a4d670
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\parent241.py | b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\admin241_pc01\first_service241.py | 0f531580f2317e49ae00c9c07f88fb69ab3afaf61b66cf2715c0d47286733d33
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\trust241.py | 42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip | 14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.tsv | e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\RECIPE.json | e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\environment.json | 4b9861a3094ad87cebe940c8b568619f31cac9816f8eb0950251a81c151c8160
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\models.review.json | 002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c
C18 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\PAIR_UNBOUND.json | c9586c8161a0a11ad7c3009444cf02c02fff6f76b3acb2874aad41d38967a4d7
C19 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\ORIGINS142.json | fbccba660ec7513097f100ced1a753321970d7644c31276b2dffcdee1d90fc10
C20 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\peer13.py | 909bf26f799ebac4ec927f08f27dfca53de2507f9b5fd39ee7346cd798ef8f31
C21 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\peer01.txt | c2d21c0cf344d83ee504b0f28434dcfcc17d5935b8579156574ce8895e4f3370
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\verify_pc.py | defc641b13377ed73f959660e766d4460c077a2b2fd03a1d8da217c66a2833eb
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\VERIFIED.json | 060791e4667853963bc23e9ebbdd048472a206a394b017291c706df2a6c7f716
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\verify_pair_r2.py | 1e33b64abcf8db097b391577f40c2675ef0431a0a2461de57c3874e5adfef187
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\PAIR_CHECK.txt | a8ee54826edc9f6dca39fb957f8cba7cce4be0d49da158edbb8576b976787020
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C27 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C28 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\FIT_TIMING.md | 2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\admin241_pc01\STATIC.json | 270d9d35c2c9fcf9ab5449ea067c156d1e9719f616cc56b10e6d77db0700c7f9
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\admin241_pc01\TRANSFER241.md | 705959a2c1a378e72a415a831b2d419f23cfed347ab661744cff7aeea744969a
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\verify_pc.py | 5a35df0fd2f916c9f02a950a16037d02604b2567a380e9359c24726bb8ec1713
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\r2\verify_pair.py | b69b641b76db11da3a8af5042c13a5dac11feb5f9e985f2209f5a5496a8938bf
```
