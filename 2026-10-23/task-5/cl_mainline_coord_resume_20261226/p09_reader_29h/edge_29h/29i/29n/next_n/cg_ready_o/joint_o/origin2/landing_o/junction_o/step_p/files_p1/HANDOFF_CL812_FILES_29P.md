# P09 29P 独立文件用例交接 [C2301][C2307][C2330]
Tier 1 - 本机七项文件用例的十五项观察符合原计划。管道首例仍停，实际撤读和独立归档未证 [C2311][C2313][C2335][C2340][N01]。
Action: none

## 0 续令与原停件 [C2301][C2302][C2313][C2314]
仅接第二项 CL812 本机增量。原单与相邻回执摘要核符，沿第七版两技能和纪律 v4。原首件、诊断停件及其相邻回执保留。上次定位到连接层，未证明原因。本轮无管道探测、重连、换通道、接站或实物操作 [C2303][C2306][C2311][C2312][C2315][C2316][C2327][C2338][C2340]。

## 1 独立入口和原判据 [C2307][C2308][C2309][C2310]
原 verify29p.py 第 149–199 行 run 整体依赖连接，未调用或改写。原计划第 2–4 行的完整传输、短帧、双方实际退出及涉及连接的错入口拒绝均保留未验。可单独调用的原代码为 verify29p.py 第 132–137 行 race、local29p.py 第 21–24 行 exclusive、第 220–242 行 withdraw_first、第 245–252 行 archive_once，以及 cg_supervisor_o.py 第 89–124 行文件读写与比对函数 [C2307][C2308][C2309][C2310][C2327][C2331]。

先固定 SCOPE_FILES.txt、PLAN_FILES.txt 和 files_only.py。静核确认独立入口内两段用例与原第 152–161、168–198 行逐行相同，仅将自造文件根置于本次新目录。未注入结果或调用收发入口。首次执行前后绑定一致，静核与文件运行错误流均空，文件入口退出 0 [C2327][C2328][C2329][C2330][C2331][C2332][C2333][C2334][C2335][C2336][C2337][C2340]。

## 2 首次观察和边界 [C2330][C2335][C2340]
- 排他。两个新进程争同一文件，退出码排序为 0 与 24，保留的进程号对应成功者。这里的退出码只属于竞争用例 [C2308][C2328][C2335]。
- 身份及移交。只改 ctime 后以 generation 拒绝，未写 pending。正常同卷移交后原名消失，设备、文件号、长度和修改时间一致，移交记录读回相符。重复占用 pending 遇 FileExistsError。目标已有文件时也拒绝，两件均在，未出 moved。移交后未重开载荷 [C2309][C2328][C2335][C2340]。
- 归档和读回。原第 191 行自造回执为 fiction=True、pid=123、exit=0。仅改摘要以 account match 拒绝，仅改退出字段为 1 以 archive scope 拒绝。合格自造件写入并核对成功，重复写入遇 FileExistsError，另行读取仍与原字节一致。函数检查传入字段，未取得实际收发退出证据 [C2308][C2309][C2310][C2328][C2335][N01]。

## 3 管道地址与生命周期静核 [C2308][C2309][C2313]
local29p.py 第 40–45、67–69 行从同一 token 构造 Windows 地址 `\\.\pipe\cgdev-` 加 token，使用 AF_PIPE。verify29p.py 第 101–114 行把同一 token 交给两端。第 62–86 行显示发送侧先监听再发就绪信号，接收侧等就绪后连接。local29p.py 第 83–110 行在 accept 返回或抛错后才进入监听器关闭分支，第 104 行客户端调用在对端核验之前。源码未证地址差异或提前关闭 [C2308][C2309][C2331]。

原接收侧连接在后续异常处理块之前。原 accept 未设显式期限，verify29p.py 第 115–129 行依次限时等待接收端和发送端，接收失败或超时后缺少限时回收仍阻塞发送端的分支。该缺口不能解释诊断时的 FileNotFoundError 和错误号 2。原拒保持，未修改程序 [C2308][C2309][C2313][C2315][C2333][C2334][N01]。

## 4 底单及未证事项 [C2338][C2339][C2340]
底单列本段命令，审计核对绑定、直接调用、首跑记录和自造文件清单。原导入依赖与接口依据按原件列示，未据此推定现场运行。文档门按设计读取绑定。文件移交不证明原权限已撤，另行读取不证明独立保管或不可变归档。未补发授权，未推进下一颗 [C2317][C2318][C2319][C2320][C2321][C2322][C2323][C2324][C2325][C2326][C2327][C2340][N01]。

```claims
C2301 | sha | cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C2302 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C2303 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2306 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2307 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/PLAN_29P.txt | da060bba9f0d6a1f1d13a5e572334c50fa27c820f8f7e32c0cf6c97760c4c338
C2308 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/verify29p.py | fb04606aa078bdafa89cd9d8cfd7ac6709ae791a2ca89c60a8453f6a69c99668
C2309 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C2310 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C2311 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/STOP_CL812_CONTACT_29P.md | 17261accbf6bdd21e995c5aba4c33c2dd6832b5cb2e6949c85df45d78c36e455
C2312 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/CLAIMS_STOP_CL812_CONTACT_29P.txt | f3af53a64b4be639b2a7cea2c7b420a146bb329474939a7dbfbd5923e1dc85a7
C2313 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/STOP_CL812_DIAG_29P.md | 4bd65dca1e0716ebf5cb37ef9610cbf3b02f531724540ad380bb379d139f37fc
C2314 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/CLAIMS_STOP_CL812_DIAG_29P.txt | a76605d3bc176cc61ac8383dae24091804fd8e1bf280c662e7de49af134393a2
C2315 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/records/scan_diag.txt | 096eb99a105043ee42bb2df58f174f0bfd092ea376286745d7a0f657e2584d5e
C2316 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/records/audit_p.txt | 0aef3d60e4854e76b71a281cae6aea981c6413135d1a745e50e04db14975af32
C2317 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C2318 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py | a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094
C2319 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C2320 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C2321 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C2322 | sha | cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py | fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49
C2323 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C2324 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/ready2/INSTALL_READY2.txt | cf91276404edec5d41f250761d0bed3c1319bb1602fceb362ac3041603c66316
C2325 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C2326 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/PORT_JUNCTION.txt | 02206e7c8d3ba8488732bfd920e8363314322da5af45595653768be3b07336de
C2327 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/SCOPE_FILES.txt | fe22a624479c27ab7803e68bdc4b184d053aff97fd01a8b37fefa72efe393ad2
C2328 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/files_only.py | 874f5d067be36e59c80b1f8577f8359de0f24ba69a40276013c3f6bfdc395d43
C2329 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/static_files.py | 4b04ff52031477e0480332c7e94ff03439dc140226b4f5222403674ec4c7070a
C2330 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/PLAN_FILES.txt | 74b51f1321f248c9cd672cd28eef6e1b4659472ec12b2d765b6da4d28272efb2
C2331 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/static.txt | d4a0f791d2cb297cd76d494c2970efca980ec8227d316c360c8dca50bbd05ce9
C2332 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/static_stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2333 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/pre_files.txt | 3056d938f01f405a2ad74878579c915dfd1850020cffbb50cf0601746774766a
C2334 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/post_files.txt | 3056d938f01f405a2ad74878579c915dfd1850020cffbb50cf0601746774766a
C2335 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/first_files.txt | 22d1b30b4343d9232abcf0ede47c543e45ac89f3bb68ee867548c3c4a4440e1d
C2336 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/stderr_files.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C2337 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/rc_files.txt | 13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354
C2338 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/ledger_files.txt | 38278c042e07823897e0bc3525e7c3b529debcda956400f22abc60c257710eca
C2339 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/scan_files.py | 3a65afca8976599dbbe67a698a5457713d9b44f475f39277e0e1982a70b3af55
C2340 | sha | cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/files_p1/records/scan_files.txt | 5d4adbb190de40ebf13442c5584fb5c4ff7e65ab7dcd52ef707c5b1623ec2de3
N01 | nocode | 文件局部通过不证明连接成功、实际撤读、真实退出或独立归档。管道错误原因仍未证。
```
