# MTR nuPlan 交付文件身份核对

Tier 1 - 仅限原派发的本机核对，原文与首次拒件保留 [C90][C91][N01]。
Action: none
台北 2026-12-26 14:51。原报告 [C06] 的 C58 被同名前缀文件触发 [C07]。原测试第 1 至 20 行明确列三种合成分支，在第 19 行按固定摘要载入被测的主件提交函数。第 7 至 17 行的函数实现仍在原件 [C04][C05]。依 [C41] 核准另稿如实区分，原岗保留两份来源并分别绑定，注明独立测试使用原实现的具体行号和依据，不改变评分次序，不运行两文件 [N01]。

SUPERSEDED-OK after_host22.py 同目录 after_host22_test.py 为加载前者并注入合成故障的测试，不能代替被测实现 [C04][C05]。

沿原交付单核对最新的本机 08 同号行政回执，补充时序后另稿交核。旧件与拒绝记录保留。无远程查询、实验读取或写入授权 [C90][C91][N01]。

```claims
C04 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C05 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22_test.py | 949a10e0a8d6b18b781954606c191be2871a4b4564a8b6483956d6fc950e11c0
C06 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\REPORT_NUPLAN_RETURN_20261226.md | a9cd3d43881c6f1f5d6e978f15df35a420d33a647c7824111eb453796fc6fad2
C07 | sha | T5\cl1332_mtr_nuplan_118\return26_codex01\records\gate01.txt | d886ca28a5040ef3fd57ec206e9e167bfc96974a2978b0b796c4ccd195fec479
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C90 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt | cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca
N01 | nocode | 统筹对测试与被测程序的文证判断及续交安排
```
