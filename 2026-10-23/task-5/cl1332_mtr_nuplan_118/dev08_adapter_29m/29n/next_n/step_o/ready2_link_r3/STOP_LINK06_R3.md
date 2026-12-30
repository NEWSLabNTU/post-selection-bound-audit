# 29O 第二段　06 本机首次合成停报 [C8700][C8701][C8875]
Tier 1 - 首次合成退出 1，未完成接入验收。本件只交本机行政证据 [C8892][C8893]。
Action: none
台北 2026-12-29 21:32。118 环境原岗按第七版 research-core、research-analysis 及 v4 在本会话交接。原候选未签发，未取业务输入，本次补件无站点操作 [C13][C27][C1800][C4038][C7600][C8720][C8723][C8884]。

## 0　第零步
原令、相邻回执末行与填时后正文、纪律及本轮四份原证均已核符。首拒一个同源提示。原诊断记录生成器重复解码的首错，另件记录保存列表副本时调用字符串接口出错且退出 1。统筹准予并列，与原证用途一致。首稿、首拒、原空副本、两处工具修正原因、诊断和差异均保留 [C8874][C8875][C8870][C8871][C8885][C8886][C8805][C8806][C8807][C8808][C8809][C8810][C8812][C8814][C8816][C8817][C8819]。
SUPERSEDED-OK diag_builder.txt 本会话统筹对第 2 项两份原证的处置准予并列。diag_builder.py 先打印的原值诊断记录生成器首错，diag_builder_exit.txt 另记该次写副本时出错且退出码为 1。两件各保留其原始用途 [C8805][C8806][C8809]。

## 1　唯一文证增量 [C8887][C8888][C8889]
原验收器按同目录固定名称收计划与回执，故在同层 ready2_link_r2 留同名另版，旧件在 ready2 继续保留。填时前只增上列一行，反向移除该行可还原原稿全摘要。原版与本次所用验收器逐字相同，原程序仍指向原三件和同一任务目录。差异和完整核对见 records/plan_only.diff、records/copy_link_r2.txt [C8876][C8877][C8878][C8887][C8888][C8889][C8823][C8879]。
计划填时后 ed2a945140adb327c181bf19e612c50206dde4277381484f95abf342cafa1e0f [C8824]，相邻回执 b8d4d2e599771c1f95b8a99fe4dee6632befb4e56d07ac709e29b52de8b5090f [C8825]。文证通过限该计划 [C8826][C8875]。

## 2　验收计划及首次现场外结果
验前锁定四行计划。accept_link06.py a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c [C8879] 与原件 [C8823] 一致。A 八项，模板仅换第 12 行、单改退出记录须拒。B 三项，先留证再交参，单改应答须拒。C 三十七项，原身份与同号交入，单改父号或成员须拒。D 七项，接入手造模块与行政映射，单改模块或串用证书须拒。逐项预期与来源沿原计划，无调整 [C8824][C8825][C8866][C8831][C8839][C8840][C8842]。
首次运行仅完成 A 的八项，观察值逐项符合。记录第 40 至 48 行在首个 sample 退出 1，尚未到 B 第一条比较，B、C、D 共 47 项无结果。原输出 records/accept_link06.txt 73a390121844b3c3fc13f8cc35964f19039d681588378bc5e1ee35b695658f70 [C8826]，终端与命令 records/terminal_link.txt 663b0470c7ea173f9747675fe0afd9ad2e2e38bcdd5bcdc97b3139284c791bea [C8880]，已写出模板差异 records/worker_link.diff e19a9b2a644b8b4b2e53e00f6abed53a326ad40e68388e1c16a6a0679b13422a [C8827] [C8890][C8891][C8892][C8893]。
原值诊断 raw_link_module.py 94dd83aba4f6c83cf9ef96bb1ee7898ce2071d0f6e97171cbb73cf60294e509e [C8881]，records/raw_link_module.txt ac1e88a1d41552e57bcc0588750ea72f6f828862cab8ee1602cb7f91e7e04801 [C8882]。验收器第 105 至 106 行以 ModuleType 和 exec 建替身模块，指定编译文件名未给模块全局 __file__ 赋值。候选第 141 行在求路径比较的左值时抛出 NameError。尚未到达独立核身，不能据此认定业务路径不符或已通过 [C8894][C8895][C8896][C8897][C8833]。
本次许可要求程序保持原样。最小待裁定项为只在另版验收器的 sample 中把原手例已有 argv 的第一个元素赋给 link.__file__，维持原候选、路径检查、原参数与全部预期。未作此改动，未复跑 [C8879][C8882][C8820][C8821][C8822]。

## 3　前提与破坏性命令扫描
本岗 Codex 会话自原单至快照 90 次调用。scan_link_r2.py 3b87ebb164c970e830ead485917c5be7d97cc6db7203007bb34540a15c567670 [C8883]，原样附 records/scan_link_r2.txt 0be57fe3511c1f25efe632cb81a1c5e5d04f0c3a520be8b655cb05f935e80fdf [C8884]。第 2 行给起止，四处输入命中为包装器守卫字段和扫描说明。逐行文件角色及动态补列在底单。先前独立容量单已交还，原号、记录行段与时刻见底单末段，未再次发送。后续仅本机底单、停报、文证核门和回执读回。未缺已应生成的行政原件，未执行的比较无结果 [C8898][C8899][C8785][C8786][C8873]。

SUPERSEDED-OK owner_primary29h.json 仅用原派单点名的行政原件、原摘录或其绑定接口版本，旧读取许可不沿用 [C4038][C7600]。

```claims
C7600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d
C8701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt | 3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637
C8785 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\HANDOFF_P12Q_29O01.md | 3587955f138624d863b50fcbf27228cd284ec851f7019987a3f2f2d339cce50d
C8786 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\quota_o\ready2\CLAIMS_HANDOFF_P12Q_29O01.txt | 64227012259d2f4ccec5764ec1c6913d80a4359b32fdb9512a0351bfca0c8ac2
C8804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 06b0c635b8b632f0c588dc4ffd90dc689372df361e77f0155556e4c9c510a0bb
C8805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\diag_builder.py | 4ff3e66c22c2d0e7697c74da0041829e60504637352a9f208b7d5c08210f1b27
C8806 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\diag_builder.txt | f372541880b46f2f3c0d395060f272c50b42fdfb4a0fd30261111c3b263299f5
C8807 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\builder_first.js.txt | 1dedadd0a78fdfb961644818d954f039768143416539ce5ddcad3aaed0745a07
C8808 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\builder_first_error.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C8809 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\diag_builder_exit.txt | 580dfbac98ed872b0cbcd74a4c168eadcb3199bd2c65c7a5cf577818c8cac9fc
C8810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\builder_e\REASON.txt | cfd0ce2c111a39a7a2255bc5aa28b4636e8976edaf057a7fc2a4963703f67d5a
C8812 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\builder_e\records\edits_e.txt | 6e92abe893eb16eca6d3995fa752aa94f2a984d636f149b69fe904c48ef6d0b1
C8814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\builder_e\records\diagnostic.diff | 8b2cdabd98eb4fcf08d799e571c0d0704216706be606e5fd2219b81e028de82d
C8816 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\builder_e\records\builder.diff | 9e523ee70f0f91476c820e3d2dcd3a74c6e1692d848a39b05a65e146e8657a0e
C8817 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\builder_e\records\diag_builder_e.txt | c134cc6dd9b1dbfccb5ecc27a79914b40e168b33d29c6f39b6b163c20084d725
C8819 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\builder_e\records\builder_first_error.txt | 50b4b55240bea417b7ee3cfa81b1449ab240cb8808dbde44ef0da1cc6c34b96c
C8820 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431
C8821 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\WORKER_LINK_06.in.json | ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2
C8822 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\MAP_08_ADMIN.json | a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402
C8823 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\accept_link06.py | a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c
C8870 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\PLAN_LINK06_gate_first.txt | 18b4140310b89274b1af3ce54b23bf1de942083548aabf023965683cdf1af9f5
C8871 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\PLAN_LINK06.md | ab5e1966490e7299f8685e5f7779c8ce60b69dfde41347d0fa58132dbe352ee3
C8873 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\scan_stop_link06.txt | e58790a1bef1ca4db578d05739e8e14d86ac2f807914dcab9e9b6f2e84893baa
C8874 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\zero_link_r2.py | 397753d0e705d08425b349aea6bd7e4a897208c48c03cc4afd27179f601d880b
C8875 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\zero_link_r2.txt | d9f7ddf15d623b9196f259d428c60b5211b218db5bcc89c546e177bd163100e8
C8876 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\copy_link_r2.py | a876bec341ace9775429f401e6cd7bf05fe072bbcc162ec44b917040d75465c9
C8877 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\copy_link_r2.txt | d9ea551e96c6191af83dc8e5fe032f584b4977ec04ac8aa3b38f3ff7451a8aae
C8878 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\plan_only.diff | 0a78927b94ba3facc81f4ce53a08ee30f0f3a8ef2efdbc93a4215510d1d4ea46
C8879 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\accept_link06.py | a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c
C8824 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\PLAN_LINK06.md | ed2a945140adb327c181bf19e612c50206dde4277381484f95abf342cafa1e0f
C8825 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\CLAIMS_PLAN_LINK06.txt | b8d4d2e599771c1f95b8a99fe4dee6632befb4e56d07ac709e29b52de8b5090f
C8880 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\terminal_link.txt | 663b0470c7ea173f9747675fe0afd9ad2e2e38bcdd5bcdc97b3139284c791bea
C8826 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\accept_link06.txt | 73a390121844b3c3fc13f8cc35964f19039d681588378bc5e1ee35b695658f70
C8881 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\raw_link_module.py | 94dd83aba4f6c83cf9ef96bb1ee7898ce2071d0f6e97171cbb73cf60294e509e
C8882 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | ac1e88a1d41552e57bcc0588750ea72f6f828862cab8ee1602cb7f91e7e04801
C8827 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\worker_link.diff | e19a9b2a644b8b4b2e53e00f6abed53a326ad40e68388e1c16a6a0679b13422a
C8883 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\scan_link_r2.py | 3b87ebb164c970e830ead485917c5be7d97cc6db7203007bb34540a15c567670
C8884 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\scan_link_r2.txt | 0be57fe3511c1f25efe632cb81a1c5e5d04f0c3a520be8b655cb05f935e80fdf
C8720 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 4 | contains "新建 ready2"
C8723 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_PREP_LIVE_LINKS_29O.md | 6 | contains "最后一行的实际启动调用"
C8831 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\records\basis_live.txt | 156 | contains "worker 12 ionice"
C8833 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\link06.py | 148 | contains "grant = keeper.checkout(dict(t))"
C8839 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\accept_link06.py | 260 | contains "link.main()"
C8840 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\accept_link06.py | 283 | contains "C.no_release"
C8842 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\accept_link06.py | 294 | contains "def mapping(m)"
C8866 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2\accept_link06.py | 309 | contains "dict(A=8,B=3,C=37,D=7)"
C8885 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\zero_link_r2.txt | 28 | contains "only first rejection observed"
C8886 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\zero_link_r2.txt | 36 | contains "original exit and sidecar error observed (1, True)"
C8887 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\copy_link_r2.txt | 37 | contains "single insertion observed 1 expected 1"
C8888 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\copy_link_r2.txt | 39 | contains "acceptance and prior scope unchanged observed True"
C8889 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\copy_link_r2.txt | 42 | contains "same tester observed"
C8890 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\accept_link06.txt | 32 | contains "A.link observed True expected True"
C8891 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\accept_link06.txt | 39 | contains "A.stages observed"
C8892 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\accept_link06.txt | 48 | contains "NameError: name '__file__' is not defined"
C8893 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 23 | contains "raw terminal exit 1"
C8894 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 26 | contains "m=types.ModuleType(k)"
C8895 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 27 | contains "exec(compile(data[k]"
C8896 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 75 | contains "Path(__file__).resolve(strict=True)"
C8897 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\raw_link_module.txt | 82 | contains "unloaded plain ModuleType keys"
C8898 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\scan_link_r2.txt | 99 | contains "call count 90 lexical flags"
C8899 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r2\records\scan_link_r2.txt | 677 | contains "12852 only"
```
