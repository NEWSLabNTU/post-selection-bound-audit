# 本机接收器的两个文件名变更验收计划 [C980][C981]

Tier 1 - 若沿用旧占用位置或放过失败回执，可能造成错认或重复受理。本件仅作本机验证 [C933][C980]。
Action: none

## 第零步 [C974][C975]

新单和旁证已核填时后绑定及末行 PASS。本机原号四件与原请求、时间和退出对应。连接阶段未通，原号保留。另号帮助同样超时，不据此重发。与新单依据未见矛盾 [C975][C976][C978][C980][C981][C982][C983][C984][C985]。

## 验收计划 [C980][C988][C1800]

各行共用 records/test_resume_g.py，脚本路径及 SHA-256 见 C988。只提取原自造双流函数和用于核对的纯函数、独占写入函数，不载入真实入口，不取历史业务内容。两种回执均为模拟行政例。先核文证再做一次，保留原差异与记录 [C933][C934][C935][C979][C988][C989]。

|性质和依据 [C980]|通过例 [C988]|单项变化与预期 [C988]|
|---|---|---|
|请求和入口同版|原收件器只换 claimed_g_resume.json 与 admin_g_resume.json，逐字对回，原口和请求绑定不变|改回一个旧文件名须判不相同 [C932][C933][C979][C988]|
|行政解析|复用原双流，STORED 与 MISSING 各按原意成功，两版回报完全相同|请求、存本、外退、尾流、两路错误流、编号、站退、主机、摘要、结束时间各单改一项，逐项核两版同因拒绝 [C935][C979][C988]|
|独占写入|在 records/synthetic_resume_only 内分别独占新建模拟件并读回，正式新位置未占|以已占位置为反例，单改模拟标志，同名再次写必须报 FileExistsError，原件不变 [C933][C979][C988]|

## 前提与审计 [C980][C1800]

原审计口、收件器、请求、已存原例及本次候选是前提。文证及检查脚本为工具。逐件底单、命令扫描及原始输出与主件交接合附。正式接收和现场不在本次模拟内 [C854][C932][C933][C934][C935][C979][C988][C989]。

```claims
C854 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C932 | sha | T5\cl1329_keyan11\four_tables_28g\request28g_wf.sh | ed624d5a3ee9d2f41eeb8ca81381bb455e0c2779811f2c5d72648e955a71f13f
C933 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_wf.py | 7751cfdddcf987722d6fc65337698d58c2abdeba03036823f3cf27c3b65cd695
C934 | sha | T5\cl1329_keyan11\four_tables_28g\synthetic_g_wf.py | 5f9a587910131801ab1b6b984ce8a4f1abc96620e22af79564fb181d27ea6a5c
C935 | sha | T5\cl1329_keyan11\four_tables_28g\check_g_wf.py | 6c9b3a07546f7621b553c7aab2a842404e36b1e57fead22af651be65f66f2f3f
C974 | sha | T5\cl1329_keyan11\four_tables_28g\records\net_zero_g.py | f0f6d83abe398cb7bb8235ebb554fb1718fdfcfe3bedf855fcc18600ee35fa72
C975 | sha | T5\cl1329_keyan11\four_tables_28g\records\net_zero_g.txt | e3962d932faac0e367410c016b90adba108c81de44485d989b0b9ae919479797
C976 | sha | T5\cl1329_keyan11\four_tables_28g\records\net01_command.json | 120dedaa97ffb3bafc4997e61808fabb97e63f4e1f2b7ac2c1366cb92766ed5e
C978 | sha | T5\cl1329_keyan11\four_tables_28g\records\net_end_g.txt | 4ec97fe2b5d74e8a5054c393b933f20bbc3a02825f496f9b2436772c4a7b32e6
C979 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_resume.py | 4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01
C980 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W28G_NET01_AND_LOCAL_RECOVERY.md | a8d5eaf2718857820e1c990ec2f4551cba847ea2e930c85b1fa7d24101352492
C981 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W28G_NET01_AND_LOCAL_RECOVERY.txt | f26bb7174b3ced81d9bde9a8e155823be97d4d1b3f458b560421dd14faabefc8
C982 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\meta.json | 370a907cf84e21b12ac8c57f5225f08daa6ca2a29c5ba6b439c660c35b9dea27
C983 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\request.txt | 6f62a00953064ffa9feb3e610a2752019f66b2640620b4182f60009265073922
C984 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C985 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12758_10.4.42.241\stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C988 | sha | T5\cl1329_keyan11\four_tables_28g\records\test_resume_g.py | 169001c042bdf52c1221bd52cca84c9525b9e0577df439703b597c8fc4d15d94
C989 | sha | T5\cl1329_keyan11\four_tables_28g\records\gate_local_g.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
