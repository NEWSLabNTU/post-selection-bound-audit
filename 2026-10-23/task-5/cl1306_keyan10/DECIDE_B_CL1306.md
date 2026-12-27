# CL1306 · 仅 Wayformer nuPlan 在 241 的开发盲拟合 · 签收证据差异 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 11:30 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C001]


**需要决定的只有，若仍不能证明桌面记录独立于执行账户，是否事前改用较弱的双端证据。** 建议保留原 B，先不发三令。若选择下文修订，必须在启动前单独签准差异及其适用稿，绝不倒签。无需你保管设备、逐次记账或建设服务。[C001][C004][C005]

## 有效范围和原话 [C006][C007][C008]

- OWNER_CL1227_O4_B_SIGN.txt 第 2–8 行把 O4 补充及首次尝试范围分别绑定到 CL1226 两份文本，摘要与原件吻合。ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md 第 33 行“若成功已提交而归档完整性待核，锁定首次成功、暂停复用并报负责人，不能当失败重跑”。第 35 行“始终不明则该项留缺、如实披露，任何偏离另签”。[C006][C007][C008]
- OWNER_CL1302.txt 第 41 行“若已有可用的独立现场见证能力，优先 A。现场无法提供时，采用经审程序严格完成声明及独立持久签收的 B 方案。”第 43 行“明确 B 能证明的范围及其局限，O4 首次成功锁定规则保持不变。未取得可靠独立签收时继续暂停。”[C004]
- OWNER_CL1303.txt 第 417 行“区分桌面日志保管职责与独立归档签收能力。”OWNER_CL1304.txt 第 267 行仅转日志职责，第 281 行“B 必须具备可信程序的完成声明及有效独立签收。O4 首次成功锁定保持不变。”OWNER_CL1306.txt 第 103 行要求单报，未变更签收。各份原件绝对位置依文末 T5 相对路径，附完整 SHA-256。[C009][C005][C001]

## 原法能做什么 [C010][C011][C012][C013]

正式 supervisor.py 第 340–347 行先提交公开成功，后移名、收回权限、同步。第 84–93 行有权限错误跳过分支，第 195–196 行已提交后异常仍可能返回成功。单看成功加零退出，会把尚未归档当成可复用。[C010]

保留原提交点，复用 CL1302 严格版第 173–216、222、387–391 行。目标不存在、唯一写者为先决条件。核移名前后同一目录，收权至 000 并回核，同步目标父目录，相关目录描述符关闭均成功后才从主管发一次不带数值的完成位。工作进程不继承通道。外层改为本机父子私有通道与 waitpid，记录子进程、尝试、原公开回执定位、原始退出或信号和声明状态，缺包、异常、退出不明均待核。外层原始等待与完成位各自保留，桌面另对公开件。未打开任何正本或盲件。[C011][C014][C015][C016][C012][C013]

B 只证经审代码走到规定点，不能证独立看见操作、文件内容正确或断电恢复。源父目录为 0300，未证明可同步它，目标父目录同步绝不可略。默认不把执行端外层记录当签收，程序只给 PENDING。[C010][C011][C012][C004]

**首先满足原条款**　沿已有桌面记录方式，由经批准的执行域外接收者在已有分权边界内，对同一预记号、主管声明、退出与首次成功逐项签收，持久保存、独立复核，执行账户无权改写或删撤。能举证即可，无须专用服务。现有依据只证明指定日志保管人，不能证明归档签收职权或执行端无改写权。同账号不同会话及事后哈希无法补足这句。[C004][C009][C005][C001]

## 现在需要负责人决定的事项 [C001][C005]

**建议维持。** 本阶段保持暂停，其他主线不变，新增计算为零，等待时间未定。若确需在现有条件下办，下面是唯一替代，证据强度确实下降。[C004][C005][C001]

**可选修订原文，未生效**　仅对 241 上 Wayformer nuPlan 开发盲拟合 06、07、08 各自首次尝试，将 OWNER_CL1302 第 41、43 行及 OWNER_CL1304 第 281 行中“独立持久签收／可靠独立签收／有效独立签收”替换为“负责人事前核准的现有桌面保管人，以不同于执行会话的核对职责，预记固定运行号及程序摘要，同号核对主管归档完成声明、服务器公开首次成功、外层真实退出、时间及访问记录，持久保存两端回执并回核。承认未证明技术上不可由执行账户改写，不宣称独立签收。缺证、冲突或中断锁号停报”。其余原文不变。仅凭非数值声明不核准复用。[C004][C005][C008][C012]

**后果及代价**　可发现普通错绑、失败和漏归档。若两端同时被有权改写者改动，无法独立排除择次保留成功、漏记或破盲，论文必须交代。按原重绑顺序核入口、程序树、三颗配置、启动参数、外层和授权摘要，取消原单纯工程性的独立观察服务建设。预计补齐绑定与双端核对约半至一人日，按一次更新、一次交叉复核估，未含独审和必要的变更演练。原 CPU 每颗上限 28,800 秒，零 GPU。原 O4 未知停、首次成功锁定、残件隔离、第 13 项及 7b 不变。选择修订也不批准部署、演练或三颗启动。[C017][C007][C008][C005][C001]

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

OB00 [C001]　H91 [C002]　H92 [C003]　CC18 [C004]　AA00 [C005]　B05 [C006]　B09 [C007]　B10 [C008]　CC19 [C009]　B06 [C010]　OB37 [C011]　OB72 [C012]　OB73 [C013]　OB55 [C014]　OB56 [C015]　OB57 [C016]　Y03 [C017]

```claims
C001 | sha | T5\cl1306_keyan10\OWNER_CL1306.txt | d2bc7fd4f260e4e8642fd81dfec5efe10a003cdb58183c6545b4b19576cfa9b3
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C005 | sha | T5\cl1304_keyan10_execution\OWNER_CL1304.txt | c1f7ee07c66cd4b597ce2235e91a1acd01cb8334a6d58d97e2baf4511af026c3
C006 | sha | T5\cl1227_wf_o4_b_owner_record\OWNER_CL1227_O4_B_SIGN.txt | 1d1dfec134e25a62fd8e3b29c589d89fafdc2eca9c3b80b1bb7a7f46f1821b4f
C007 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C008 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C009 | sha | T5\cl1303_keyan10_mainlines\OWNER_CL1303.txt | 066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9
C010 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C011 | sha | T5\cl1302_keyan10_preparation\site\b\cl449\supervisor.py | 158b5f43274438c540b743b6070bee68c3a16d7e0ee73ac956b4334bcc050db0
C012 | sha | T5\cl1306_keyan10\nuplan\outer.py | c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f
C013 | sha | T5\cl1306_keyan10\nuplan\B.diff | c76567183a4b7ee623840bfd2dfa2b92ee3e634ee26b0acf92cb21d9234d4ce6
C014 | sha | T5\cl1302_keyan10_preparation\site\b\outer_wait93_r3.py | afa443b9b652e6ef803740a3e9d8ecce1a52a94f34c6cd1b3b36598dcc477cc7
C015 | sha | T5\cl1302_keyan10_preparation\site\b\launch241.py | 53bf07b77d97fe5b47f9bdc7aeb76cbcfdb73a3d52f9806b445288e5b7d96329
C016 | sha | T5\cl1302_keyan10_preparation\site\b\launch\blindfit_launch.sh | ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22
C017 | sha | T5\cl1302_keyan10_preparation\site\REBIND.tsv | 0653586aeaf8cb7e186d21bccdc9664e358b1796baaacb38892e0a327d580731
```
