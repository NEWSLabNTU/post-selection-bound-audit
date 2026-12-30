# 29N 两个本机辅助程序错误分开处置 [C5800][C5881][C5882]
Tier 1 - 沿已批原件，保留首拒，首次判据不改。两岗各接自己的分项，不取对方工作记录内容 [C13][C4038][C1800]。
Action: none
台北 2026-12-29 13:07。统筹裁定。原令均继续生效，先核第零步，本机另稿新名。按第 07 版和纪律 v4 留首错、原始诊断和差异，预先固定摘要，实际核准对象、比较范围与实质预期不改 [C13][C27][C1800][C5800][C5806][C5807]。
1. 118 原岗。本机首拒事由是静态检查器末行格式。C5838 原末行输出标识和输入数，源文件表为 10 件，C5839 末行是 ACCEPTED_CHECK 10，C5881 所验原文件摘要相符，C5880 漏了计数。按 A6 由我核准独立另版，准确比对原 C5839 完整末行 ACCEPTED_CHECK 10，必须另从 C5838 的 pins 字典核得确切计数，不许用前缀、跳过或仅删除计数。其他原检查、手例、拒例、原请求一字不改，先按原稿对照差异并单独留痕，再执行完整本机验收。没有动现场，不另占号。若有其他问题回报原证。原 C5840 及时间不变，待我再次交口；验收就绪即报 [C5834][C5838][C5839][C5840][C5841][C5880][C5881]。
2. 原 142 岗。我核过原命令 Get-Content -LiteralPath $mx -Encoding utf8 -First 100 因未定义 peer 误指 /mutex29j.py，工具报路径不存在，未返回该路径内容。只有原准的 reservation29l.py 已打印，后续未执行。原错、命令及证据保留。准仅按 T5 下原文件 cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py 及实际原摘要先核，显式用完整路径，不再尝试误指路径。完成原 29N 未验收部分，再按 C5878 第 2 项准备初始化候选。仅本机，无部署、接站或研究访问 [C4968][C5806][C5844][C5878][C5879][C5882]。


仅补验收退出旁证，首稿将同次输出和退出件漏分，原拒保留 [C5884][C5885]。
SUPERSEDED-OK accept_capacity.txt 首拒的原始输出，与退出件同存。后者无替代作用 [C5881][C5885]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4968 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29j\mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5806 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C5807 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C5834 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\P06_CAPACITY_29N.sh | 35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45
C5838 | sha | T5\cl_mainline_coord_resume_20261226\takeover\capacity_offline_29n.py | dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab
C5839 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\capacity_offline_29n.txt | 49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647
C5840 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CAPACITY_ORDER_29N.md | f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2
C5841 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CAPACITY_ORDER_29N.txt | 980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7
C5844 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\HANDOFF_P09_RELAY_29N.md | bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C5879 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt | d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb
C5880 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\accept_capacity.py | 4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261
C5881 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity.txt | 31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5
C5882 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\stop_path_29n.json | 7ff0a27844f0d2f592a298e3d3167dcd6d0ec2b6796d90beebf25a5104396412
C5884 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\recovery_29n_first.txt | 6a7dbae0217ca3e73210b3b4a3a878ba7a80c382dbbd5111f347c6d6a42d5b4d
C5885 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\records\accept_capacity_exit.txt | 4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd
```
