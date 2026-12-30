# P12　29K 第三项　整格计量前的程序核对 [C3500][C3501]

Tier 1 - 本机静核。若遗漏部署依赖，演练会在入读或计算中断，原岗据对应接点补齐。未发站 [C3500][C3502][C3506]。
Action: none

**结论**　优先沿现版 AutoBot。已核范围内没有证据表明共用拟合与计量必然中断，不建议将 29J 正式验收模块放入本轮。现版原读端有两个必经输入，见第二节。若不使用缓存索引，须核原岗替版；现版缺该件不能进入拟合。Wayformer 共用表不是独立部署表。整格未执行，暂无整格墙钟与峰值，不从缩量推算 [C3500][C3503][C3506][C3512][C3515][C3517][C3426][C3325]。

## K1　第零步与验收范围 [C3500][C3501][C3506]

接单时在 29J 原处核 [29K 第零步](../29j/records/zero_k.txt)，先查相邻回执存在、完整摘要、填后绑定和末行，再核现版材料、负责人答复、第 07 版两技能与纪律。原岗前件已写缓存索引与独立锚点要求；新单准另一路径，没有说旧程序已经支持。未发现相反实证 [C3500][C3501][C3202][C3203][C3519][C3523][C3502][C3503][C3505][C3506]。

沿用已验计量监督、三窗归约和原动作端人工证据。新增只有静态程序和清单核对，未引入运行逻辑或要求重做正反例。脚本 [linux_k](linux_k.py)、[closure_k](closure_k.py) 分别留 [原输出一](records/linux_k.txt) 和 [原输出二](records/closure_k.txt)，核相对层级、路径字节、依赖及程序静态可解析性。两次退出零，程序摘要前后一致。没有实际 Linux 导入、发站、配置或实物核验 [C3431][C3325][C3361][C3514][C3515][C3516][C3517]。

## K2　现有入口和最短缺口 [C3504][C3508][C3420][C3515][C3517]

- AutoBot 表共 51 行数据，不重名。第一次核 23 个表内具名件，另见源码中的绑定边。第二次依原读端过滤角色，43 项全部与部署表同路径、同摘要，按原件查源和解析；两次范围有重合，不把两数相加。原表与原岗脚本的父目录层级在 POSIX 下回到同一根。表内含额外原岗件，没有逐个验收原岗所有专有实现 [C3504][C3508][C3509][C3511][C3515][C3517]。
- 原 worker 第 92–110、144–179 行与所有者第 44–76、117–167 行要求同解释器、隔离、禁字节码、禁卡、单线程、先核软件再导入并独占新位置。第 149–155 行取授权和独立视图。读端第 164–168 行先消费缓存索引，第 197–218 行核原软件版本与第三颗重建。原程序不能用缺席件或空视图。若不能证索引整件无标签，原岗须按新令改接已签原轴并保留互核。本岗未开输入、未改管理钩子、未代核原岗签发 [C3500][C3503][C3509][C3511][C3512][C3515]。
- 原回调只消费一次 data、view、rep。分开全轴和可替换轴，核三颗与折序后拟合。动作包第 141–147 行对可替换训练残差沿双排除结果，不能直接以单排除校准替换。三颗五折共十五包，在同轮取动作与门分。已有人工证据只到对应范围。Windows 导入成功不推出现场权限、数值收敛或实退 [C3507][C3352][C3353][C3510][C3515][C3361]。
- Wayformer 依共用表核 25 项，含原保管类，另需同一监督件。原类第 13–14 行还导入本包的 origins_i。该项由原岗保管，当前共用表未给独立来源，不能拿共用表直接作全量包。原岗须给同实例读端、实际入口及专用绑定。原版本自带的 Worker 和 Supervisor 不可再套在本监督之外。没有核原岗新版私有清单或认定其不存在 [C3307][C3404][C3420][C3426][C3437][C3517]。

## K3　计时终点和风险 [C3231][C3319][C3420]

1. measured_next 第 116–152 行以一次读入起计，包括投影与抽号，再按 AB、none、A、B 的顺序在每个世界生成、三颗拟合、固定和重调。原抽号数二千，累计总段、两段共用和每世界四段共十九段。RSS 是进程树采样峰值，单位字节。共享页可重计，极短进程可能漏记。导入、部分授权准备及出口投影不在 total 内 [C3231][C3250][C3319][C3420][C3517]。
2. 仅一层监督。唯一行政流在进入 owner 前打开，返回后才投影，after_wait 在明确实退后调用一次。按原件收终态、退出码、时长、树峰、漏样、未测、失败段。退零但有漏样或阶段不全也不算完整。原保管内存不加落盘，行政管道无新增项 [C3420][C3431][C3509][C3511]。
3. 拟合需要原 Python 和 NumPy 版本、SciPy 及 psutil 可用，Linux 须允许采样自身进程树。逐抽代码每个非空分块有两道求解、精确分数证书和回核，缓存键依次数。全量的次数向量若反复不同，缓存不能免去重解。四世界对象保留到原岗接收，峰值可能明显高于单个求解。此为规模风险，未发现可据此判定必然失败的证据；不减次数，不换近似算法。没有足以支撑整格用时的原输出 [C3231][C3232][C3239][C3259][C3288][C3319][C3509][C3512][C3517]。

## K4　前提底单与命令扫描 [C3492][C3493][C3494][C3495]

同轮 [底单](../29j/records/premises_jk.tsv)、[Codex 两页记录](../29j/records/session_j.json)、[原扫描](../29j/records/audit_jk.txt) 分列 J 与 K 的支撑节号。共 61 条命令、24 个新增事件，无破坏或远端命令命中。K 的目录只新增 linux_k、closure_k、各自原输出及本件。扫描后手补采集器后摘要、底单和扫描的写入回读、两份交接、共用 gate_j、两份相邻文证和各自 gate 记录。未覆盖解释器内部、V8 或系统调用。无现场读数、服务器命令和 SSH 行段，无本轮应到未到的具名来件。原岗专件缺项按第二节，不据本单补开 [C3478][C3479][C3492][C3493][C3494][C3495][C3514][C3515][C3516][C3517]。

SUPERSEDED-OK owner_next_r2.py 只取已核原岗受托边界，不作为新一轮正式入口 [C3404]。
SUPERSEDED-OK autobot_source_29i_r2.py 只核本次 29J 清单绑定的原接口，第 29K 版须随原岗另核 [C3504][C3512]。
SUPERSEDED-OK autobot_c436_owner_r2.py 仅查原清单和实装读入前提 [C3504][C3511]。
SUPERSEDED-OK worker_ab_29j.py 依本单点名的前版入口，不推断原岗新版 [C3504][C3509]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3232 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3239 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3250 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C3259 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\weights_i.py | 08c4adff64cc61b38f6a0bdfd7719a7dbead65eb75b9dbeb43e3fdecb9dc4906
C3288 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3519 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3523 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\records\zero_cite_k.txt | af5fbf01e23bc371f7fea7f355976355cc00fe43fe6c70c890acdbaf004791b2
C3307 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3325 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\wait_next.txt | 2da2667fa770a68cb64ba37633ee81a58e2487d2d55da07d52d480dba31e9322
C3352 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33
C3353 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C3361 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\records\verify_packets_r2.txt | 039ff2b0283b18128ef98d1b0b4790028f14d98e6011c5cb9582de5d3faabd30
C3404 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_next_r2.py | c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8
C3420 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C3426 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_open.tsv | bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33
C3431 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\check_sup.txt | 702da5bd4c0b9758609b5180c04ba7e01bd91421446fef4a53cd783e79dfe7cc
C3437 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\HANDOFF_SUP_OPEN.md | 9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473
C3478 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\gate_j.py | 2d14abf45f9c076c2be93a2bf0c83c5e59e962bb02113cdf42039a28fbcfbf16
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C3492 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\session_j.json | 0321575d709a0026c1c5796f493047153726f9c4742d7d418798d114d5a651ff
C3493 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\audit_jk.py | bca4ccdfd7cab9acea7b4765451a495ef1b9c624d19d13108078ff8638ce6a72
C3494 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\audit_jk.txt | 5e369b007701bee7f7a1559da8838271c00542256cda7e01d63f4f2b2a9ad4ce
C3495 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\premises_jk.tsv | 98ce810a9ef527d394b9777ee314d3cdc91dd75d6d518f40ad8ac61f6f0f34ed
C3500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_METER_FIRST_29K.md | 2a35fca11abba2173159cfda3db9c0596c7967e6ad01dd91f3c72a798bd3785f
C3501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_METER_FIRST_29K.txt | 6f541b36c76c5953641397975a030a6af2b72811266b241cbe7fa126c7277362
C3502 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29k.json | d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f
C3503 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\HANDOFF_AB_FIXED_29J.md | 36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64
C3504 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\AB_29J_STAGE.tsv | 3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776
C3505 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\zero_k.py | 87d5446c01db4b1d9d7aa82d06eed707661b50c5e8a721545e7ad6998139801f
C3506 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\records\zero_k.txt | dcbd5e64114bff82e4257a0e7b210b79411e04b74911039146157fae3dde6c91
C3507 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\autobot_i.py | a6b853f4e3b3030055d6302f7638fe6a9cca3e8e608aa96d6511f68ab1d6682f
C3508 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\deps_next.tsv | 4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01
C3509 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\29j\worker_ab_29j.py | 92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3
C3510 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\autobot_actions_29i.py | 96b31e4d3e78b380c98e68c8386c9c937c91ac057f3bd6ab97263b5f962af2b0
C3511 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_c436_owner_r2.py | 3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3
C3512 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_source_29i_r2.py | d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065
C3514 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\linux_k.py | 4d1327866180ab46d66f66fb320d752054b31e6cbb6c22ac7d33bb81d46cb23e
C3515 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\records\linux_k.txt | 145f2bed94107f693c17b6629a818b6a7c7c892f5d9dec85dec077a4a62ecf03
C3516 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\closure_k.py | 97e3231cb97909ebbb286f6f411f772f2a101750e81c1cbedc948846e7411317
C3517 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\records\closure_k.txt | 5881db6d02fe29ca02908a0809f933ea8f665540a8224635e966573760484efe
```
