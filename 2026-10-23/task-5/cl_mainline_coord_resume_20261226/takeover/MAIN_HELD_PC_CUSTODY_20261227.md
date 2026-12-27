# MTR WOMD 主表受限接收位置说明 [C910][C927]

Tier 1 - 原口按设计写双流，若普通日志含原表会扩大可见范围。保持行政审计，数值只进当前账户独享的目录 [C920][C939]。
Action: none
台北 2026-12-27 02:03。研究规范第 07 版。依原分工仅补充原岗可用的接收位置，不重开原单，不重跑第零步，不新增实验，不改 T5 既有权限 [C13][C27][C927][C928][C930]。

统筹核到原日志目录和统筹工作目录均不只当前用户可读。已有 T5\cl_mainline_private_20261226 仅当前账户可读。允许原保管岗就此单在该目录下独用全新 mtr_womd_main_held_1227 子目录，不列上层、不读兄弟项。涉及真实值的文件、双流及底单只可在核过的独享位置，不能经共享日志或控制台明文回显。保留原口的主机身份检查、原词检、命令和时间、双流摘要、真实退出与唯一编号。已经有同等保护且无扩权的方案则沿用。只备审，未给实取令 [C910][C920][C927][C930][C938][C939]。

本机辅助首次以旧版 PowerShell 调用 Get-Acl，安全模块未能自动加载。原输出与诊断保留，只改用当前会话原生 PowerShell，原命令、目录和判据不变，另版一次通过。另一次对话显示辅助请求条数越过接口上限，解析失败即停，未重取，不作依据。两者均未接站或触及研究内容 [C929][C934][C935][C936][C937][C938][C939][C940]。

SUPERSEDED-OK ssh_log.py 只核原口 [C920] 的写入路径，不借用 [C921]。
SUPERSEDED-OK main_scope27.py 首稿辅助供追溯，改用 [C938]。
SUPERSEDED-OK main_scope27.txt 原输出保留，改用 [C939]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MAIN_HELD_20261227.json | 83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb
C920 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C921 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C927 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MAIN_HELD_PC_20261227.md | c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7
C928 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt | 77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631
C929 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_thread_display_limit.txt | f1fdcc7bad71c685368941a7ba551016597def20e86581663346bc7312b1b5f3
C930 | sha | T5\cl_mainline_threeway_20261226\DECISION_LOCAL_ACL_20261226.md | 3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7
C934 | sha | T5\cl_mainline_coord_resume_20261226\takeover\main_scope27.py | 7f99bc07c73d7b456f2b8d737d5ea62e13ad15cdeb951b07be07aaa3c7c131d4
C935 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_scope27.txt | 16c9f4527327f4f9d24e2dfafe33b2e9646474cbd4ab1f1b85157965e1c8a440
C936 | sha | T5\cl_mainline_coord_resume_20261226\takeover\main_scope27_diag.py | 2d732251cd5354e8007c35d516a4243351e10a575333c0fb0600876fa8841c3f
C937 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_scope27_diag.txt | 06c3792dabda65dbed01a2e98dc0b8d2132919c55d49f831a441f7daabf92a97
C938 | sha | T5\cl_mainline_coord_resume_20261226\takeover\main_scope27_r2.py | dfd83305af07a0dfc660db56bad53709620b0623240caac119c91d74a46c9c81
C939 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_scope27_r2.txt | 8b30666cc5ba5faffb16b79a876e375bdfc9414347f47071eed9015498bd2f03
C940 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\main_scope27_r2.diff | a7b337711294019ea75cc504f9e44c4cf12f12cfd3a2956791402386726d753d
```
