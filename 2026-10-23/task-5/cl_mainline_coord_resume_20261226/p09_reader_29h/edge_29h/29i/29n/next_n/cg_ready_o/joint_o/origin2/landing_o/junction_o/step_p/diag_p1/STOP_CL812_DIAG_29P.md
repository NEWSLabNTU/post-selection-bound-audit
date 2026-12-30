# P09 29P 本机专用管道诊断停报 [C2201][C2207][C2222]
Tier 1 - 仅定位到 Windows 管道连接失败。原因未证，未换通道、修订交付程序或重跑 [C2219][C2220][C2222][C2223]。
Action: none

## 0 原件和决定 [C2201][C2202][C2207][C2208]
首轮停件先交，原单和停件相邻回执填时摘要与末行 PASS 核符。按续令仅查本人首轮两个进程号及一次最小定位。原端点、原收发程序、原判据不改。沿第七版两技能和纪律 v4 全文，未见本岗原证矛盾。续令限确证程序错误才可另版修正，现有证据未达。文档门仅核停件 [C2203][C2206][C2209][C2210][C2211][C2212][C2213][C2214][C2215][C2216][C2220][C2231][N01]。

## 1 原进程与验收计划 [C2216][C2217][C2218]
只按首次两个记录号查询，均为 NoProcessFoundForGivenId，未见原号残留。首轮接收退出 1，发送自然退码仍未证。不将查无进程当作发送成功 [C2212][C2213][C2217][C2218][C2231]。

先固定范围和 PLAN_LOCATE.txt，诊断脚本摘要 19f70cd445f4502e4b63719e77c440eb9e841951a7a486ef7e03fa4da61ad874。仅调用原 verify29p.py 的原收发函数一次。预期完整十四帧、EOF 和双方退出零。反例沿原短末帧应拒，本轮只定位原失败，未运行其余用例。分进程逐条保存调用点、异常类型和错误号，独立等待及回收只指向本次创建时持有的进程对象、PID 和句柄 [C2209][C2210][C2211][C2219][C2220][C2231]。

## 2 定位结果及停点 [C2221][C2222][C2223]
- 两个占用标记内容一致。发送侧 listen 已返回，进入 accept 后未见返回。接收侧 verify29p.py 第 86 行调用 local29p.py 第 104 行 ipc.Client，经 connection.py 第 505 行到 PipeClient 第 707 行，报 FileNotFoundError，errno 与 winerror 均为 2。未进对端 PID 核验、消费或帧处理。本次仅定位连接层。不能据此断定具体命名、可见性或权限问题，也不能断言首轮空错误流对应相同异常 [C2209][C2210][C2221][C2222][C2227][C2228][C2231][N01]。
- 观察者记录接收自然退出 1。等待余下发送进程三秒后，核原句柄只终止本次自造发送进程，回收状态为负十五，非自然退出。二者回收后 alive 均为 false，身份与各自起始记录相符。诊断进程退出 1。诊断以三个独立文件保存，标准流为空 [C2219][C2220][C2221][C2222][C2223][C2224][C2225][C2226][C2231]。
- 本单保持停止。未核过的完整帧、排他竞争、异常拒绝、撤读与归档仍待验。原受托身份、可见性和实权无新增证明。无接站、实际材料、权限变更、实装、评分或另转 [C2201][C2207][C2211][C2216][C2220][C2223][C2231][N01]。

## 3 前提与底单 [C2229][C2230][C2231]
本段 Codex 操作按顺序归一入 ledger_diag.txt。scan_diag.txt 逐件列前提及直接调用。Get-Process 仅限首轮两号，terminate 仅限本次自造发送进程。原代码引用及首轮审计见原停件。未展开系统实现或其他进程。门按设计核普通绑定 [C2207][C2212][C2217][C2219][C2223][C2229][C2230][C2231]。

```claims
C2201 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C2202 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C2203 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2206 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2207 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/STOP_CL812_CONTACT_29P.md | 17261accbf6bdd21e995c5aba4c33c2dd6832b5cb2e6949c85df45d78c36e455
C2208 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/CLAIMS_STOP_CL812_CONTACT_29P.txt | f3af53a64b4be639b2a7cea2c7b420a146bb329474939a7dbfbd5923e1dc85a7
C2209 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C2210 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/verify29p.py | fb04606aa078bdafa89cd9d8cfd7ac6709ae791a2ca89c60a8453f6a69c99668
C2211 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/PLAN_29P.txt | da060bba9f0d6a1f1d13a5e572334c50fa27c820f8f7e32c0cf6c97760c4c338
C2212 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/records/audit_p.txt | 0aef3d60e4854e76b71a281cae6aea981c6413135d1a745e50e04db14975af32
C2213 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/records/session_p.txt | 2486e73741e1efdf850849499b234eba53708d0cd635c6484067a2b834ac37fd
C2214 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/junction_o/PORT_TO_ORDER2.md | bbead285bd32abc50733d833849fdb4d1119cb2cc896e5bbfbedf9316ff9e7d9
C2215 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/PORT_JUNCTION.txt | 02206e7c8d3ba8488732bfd920e8363314322da5af45595653768be3b07336de
C2216 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/SCOPE_DIAG.txt | 6ec1aca8bac3e952161d87e730e3a379aa884f1387d3c6e14cc872a2d53ea073
C2217 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/check_owned.ps1 | 7395aac37df8f69697922aefb2b6a23e06465a8f4326f2baf247f6bab7d5b2f0
C2218 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/owned.txt | 803aef3f96f99e519c0a5712f2597855104fc7aa2e419ac0e9c1e8dad0495301
C2219 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/locate_once.py | 19f70cd445f4502e4b63719e77c440eb9e841951a7a486ef7e03fa4da61ad874
C2220 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/PLAN_LOCATE.txt | 4f94c320ec181b44ab3dda2bde18ba67fb147690a45d75460c9e3a7fb372cf02
C2221 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/sender.jsonl | cc51595d5f852c84448b15a6cce4d22d0de4191f5ee6d875d5312b1e072258d3
C2222 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/receiver.jsonl | 76cb8bf8e806787c7acce3f982c4b47905a8a8f027f75d958fb9bf82f5d2ea8e
C2223 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/observer.jsonl | 83919685c70d7bb157bdac4f0bc9d927317d2bf284451d16e934d15b1c30ee61
C2224 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/diag_rc.txt | f1b2f662800122bed0ff255693df89c4487fbdcf453d3524a42d4ec20c3d9c04
C2225 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2226 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2227 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/source/20261006.send | 84ea55b115362bd68a9331374c02b6c11fd89719e9fd911c6aada0e99a861d55
C2228 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/child/20261006.receive | 84ea55b115362bd68a9331374c02b6c11fd89719e9fd911c6aada0e99a861d55
C2229 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/ledger_diag.txt | 44b556b603e12ba76b91e03291cb2b1af06f262bb0d6fe78b9e0f43a7310bb49
C2230 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/audit_diag.py | 99da4a3a73feeae354ebcc8c5bdc6ed7dd95ae18d980fc6582693bdd6c4c1a52
C2231 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/scan_diag.txt | 096eb99a105043ee42bb2df58f174f0bfd092ea376286745d7a0f657e2584d5e
N01 | nocode | 连接异常不证明具体系统成因、原域可用性或实权。停件文证通过不表示工程验收成功。
```
