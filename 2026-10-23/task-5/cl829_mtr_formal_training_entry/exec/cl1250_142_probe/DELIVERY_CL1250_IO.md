# CL1250 | 142 单次合成磁盘竞争测量
Tier 1 - 单次短窗排程证据。双训结束时间未识别。
Action: none

CL829 · cl635_skills_release_active v6 · 2026-12-15 台北时间 [C01][C14]

## 结果

07 第 1 轮在附加随机读取期间完成 18 个微批，前后两个无探针读取窗口合计完成 85 个。按各自墙钟秒数折算，加载时吞吐约为前后合并基线的 千分之 317，等量微批耗时约为基线的 千分之 3152。撤载后速度回升，但低于前窗。单次顺序比较支持存在明显同盘竞争风险。未启动 08，无法估计真实双训两端速度及结束时刻 [C09][C15][N01]。

| 阶段 | 末批索引起止 | 毫秒 | 完成微批 | 微批每千秒 | sdc 忙碌千分数 | 盘读次每秒 | 盘读 KiB 每秒 | 额外读 KiB 每秒 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 前 | 8177→8222 | 45045 | 45 | 999 | 972 | 708 | 15687 | 0 |
| 创建 | 8222→8227 | 13890 | 5 | 360 | 987 | 780 | 16923 | 0 |
| 读取 | 8227→8245 | 60130 | 18 | 299 | 996 | 628 | 14583 | 6083 |
| 后 | 8245→8285 | 45037 | 40 | 888 | 991 | 925 | 20863 | 0 |

表按原值四舍五入。微批率取同一 timing 文件末批号差除以单调时钟间隔。忙碌取 sdc 第十项毫秒差，读取取第一项次数和第三项扇区差。前后合并率按 85 除以两窗总秒数，创建单列。首版本地汇总将 identity 内的秒数列表误当区间，除法报错。保留该中间件，intervals_r2.csv 仅取四个具名区间重算。远端只执行一次 [C06][C09][C14][C15]。

11:35:25 开始观测，11:36:10 前窗结束，11:37:25 撤载，11:38:10 结束。计时文件 inode 83100354，未跨轮。未读取样本文件，无法区分训练输入分片切换。直接 I/O 私有新建 128 MiB，创建写入按每秒最多 16 MiB 节奏发起。随后每次 24 KiB，最多 8 个在途，每秒至多 800 次，低于前次单任务约每秒 20442 KiB。共完成 15241 次，约每秒 253 次。含创建加压 74302 毫秒，派发上限 300 秒。目标 /tmp3/thsxw_mtr_formal/cl1250_io_probe/synthetic.bin 原位留存，inode 84938343。无缓存操作。额外读取只达到先前单任务读量约三成，合成文件局部性、磁盘寻道、训练缓存和短窗波动都限制外推。未把附加读量等同于第二份训练 [C02][C06][C15][C19]。

## CL1220 现场绑定

CL829 核对 142 arm-a100。依赖清单 pre_run.txt [C08]。11:34:53 由 CL471 经固定主机密钥核对 PID 2751054、启动 ticks 384832075、配置命令行、挂载及目标不存在。11:35:25 激活前重核。主机 /dev/sdc 设备 8:32 挂载 /tmp3 ext4。解释器预期取同机预检值。脚本仅传标准输入，无持久脚本落盘 [C03][C04][C10][C11][C14][C15]。

| 对象与来源 | 预期 SHA-256 | 实测证据 |
|---|---|---|
| /usr/bin/bash [C11] | c5f8a98c674631609902846fae6df219b3b16d97db58cf1c1334f8eb14962bde | 激活前 OK [C15] |
| /usr/bin/python3 [C11] | 03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490 | 激活前 OK [C15] |
| pre.sh [C05] | e184eab3f08b4bb50369c58b05168407507483f120d4565de61a5ec1a660ef50 | 发送摘要一致 [C10] |
| run.sh [C07] | 1913941e60c839553d96ee2ead159ae93416d99b3e014452783c358e13cd85d4 | 发送摘要一致 [C14] |
| probe_bound.py [C06] | 60675e16fe76395c25006277e46f4660b219dcbe92a0e79e0f130a4348c4bfd3 | 目标接收后、执行前一致 [C15] |

以上 5 项均匹配，缺失、冲突、未核均为 0。SSH request.txt 为本机文本归档，实际传输摘要以 meta.json 为准。两次远程返回码均为 0 [C10][C11][C12][C13][C14][C15][C16][C17]。

## 08 身份更正

我曾将交接中的 80b94b27 前缀误认作 MIG。12 月 13 日 READ_gpu0 记录第 47 行标为 binding_config_sha256，第 2 行才是设备号。运行中 CUDA_VISIBLE_DEVICES、R3 事实、STEP_B 第 10 行和候选配置第 359 行一致，均为 MIG-1f985427-c4d5-5325-8248-9d6294931ce8，与 12 月 15 日 11:25:58 的 #3030 一致。撤回编号变化的判断。08 继续停训 [C18][C20][C21][C22][C23][C24][C25][N01]。

```claims
C01 | sha | T5\cl1250_mtr142_mig_io_readiness\DISPATCH_CL1250_142_IO_ONLY_r2.md | 5227b1832948f58e96d8d939af7cca1520dfa82c688adbb9839b686624ca8779
C02 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_IO_SCOPE.md | 9bd5f07aa383401b9ec974a0d4832d26b4c301331e5cc92526ffde964c795d66
C03 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C04 | sha | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\pre.sh | e184eab3f08b4bb50369c58b05168407507483f120d4565de61a5ec1a660ef50
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\probe_bound.py | 60675e16fe76395c25006277e46f4660b219dcbe92a0e79e0f130a4348c4bfd3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\run.sh | 1913941e60c839553d96ee2ead159ae93416d99b3e014452783c358e13cd85d4
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\pre_run.txt | 8cc88e8258e3a923e0560dc4baea748f81d8e1ce5e29fd3c73afc78e6f0bae38
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1250_142_probe\intervals_r2.csv | f03ce54fc32bb3c59918c534ad81dea240860058c4f041a504454abe4c2c7fa5
C10 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\meta.json | 66751f8e7757d517f8a2bd0f03ffa3e2278817fd8e5c8d0fc27509a15fe5f989
C11 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\stdout.txt | 6e589455f9ea5f15fb8387fdb88f93c2e5d5506b9cfae3437a60019c8c47182d
C12 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C13 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3034_10.2.15.142\request.txt | 1ba78839244d43d18dbf2225a9accc1418742cc61c2e4d4fdf2444d6d19d80d3
C14 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\meta.json | 93dcfab302e1850a5d3ca30de8c27b7c9febadefb4a9281a3b5bdda9db92d40f
C15 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\stdout.txt | f27b3e83e966dacc0b1ccc3dde6fcc1425037ee3278bf0006b49eb670fd198d1
C16 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C17 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3035_10.2.15.142\request.txt | 2d3dfea97ca765a8b474299f8c9c3bc0fcce953cf87df0493bb868d91a211827
C18 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3030_10.2.15.142\stdout.txt | a7ba53259ed771eeb9c0fc525ade97f2dcc4ed13fe5821ec5aab61c08e44eed7
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3031_10.2.15.142\stdout.txt | 0f1685a746e1b90f3080f158cf98273f693d03f70f7f74413f9ad0f8e5a307bf
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\READ_gpu0_08_20261213_192553.txt | c7ffe5fb566f8743e02da1e4044f09e7987b16fb0f843f66a426b325fa902b9d
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_two_facts_after_stop.txt | 2031f80fa9ae37794182bfd5ea775c4e73e535be284ea18767acaca9243b3c07
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 7656e9e9a8f52df815a9d8ecccf0781eec7a70b0fc8e8e8d20e7a8fe2385e6e1
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\STEP_B_HOWTO_20261213.md | c9ef552089a3af21761836ebcaf1b0a15ff64d933f0782a8929a25b14826f0cc
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_mig_binding_142_01.txt | ddb8129e7e17fa18b8f2982628db46f8d2b7032e7724f920311491781c380246
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc
N01 | nocode | Owner scope, interpretation and limits of scheduling inference
```
