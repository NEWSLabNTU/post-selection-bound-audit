# Wayformer WOMD 第三项　本机权限与保留句柄补证

Tier 1 - 原口维持 HOLD。新材料同一对象回读已验证，真实收件和索引兼容性未获证 [C1][C11][C14][C18]。
Action: none

## 0　派发与范围

已核正式单和回执摘要、末行及 16 条回执文字，另核原程序、前单及原交付相关七件原字节。未发现与本次派发理由相矛盾的实证。前稿未连接监督者，沿用原 30 例，不重跑。仅办本机增量，没有通信、占号、原程序调用或已有对象改权 [C1][C2][C4][C5][C6][C7][C8][C9][C10][C11][C19][C21]。

## 1　原父级与索引

本机固定 NTFS 卷。原日志目录自身未重定向，属主为当前用户。作用于该目录的 Authenticated Users 允许删除目录自身、新建文件及子目录、写属性。未见适用拒绝项。这一允许没有直接授予删除任意子项、改 DACL 或取得所有权的权限。目录路径存在替换风险，到深度零即止，没有再取上层 ACL，也没有以他人身份试删、改名或访问。不能据此认定已有泄露 [C12][C13][C14]。

原包装第 41 行按目录数加一，第 51–59 行允许内层超时而包装退出零，第 55–56 行追加完整元数据，含两流摘要。原源码只见这一次索引名称引用。精简至五字段的下游消费兼容性未证。未查其他项目或打开原索引。现有目录不能直接受理，需另核持续保护路径及索引的办法和受托权限，不可直接套用旧差异 [C1][C3][C4][C5][C6][C10][C11][C14]。

## 2　独立实测与剩余条件

原用户监督进程以本次新目录句柄为根，相对独占创建一个模拟子目录和五个无关文本，创建参数即带本人独享、禁止继承的 DACL。使用原句柄在子端前后核属主、唯一允许项、保护位、对象类别、卷、文件身份与链接。父端只把五个写入和同步权限的复制句柄交给一次本机子端，原柄不可继承。子端真实退出 0，输出及错误流均零字节。父端从保留句柄读回，六个身份均未变，五件逐字节一致，没有按路径复开 [C15][C16][C17][C18]。

同次三个反例分别仅变化原父级风险位、一个身份或模拟内退标记。依次拒绝为 HOLD_PARENT、HOLD_OBJECT、HOLD_INNER。外层为实退，内层超时为无关文本，未发起实际超时。结果只证明本机新建和跨进程句柄交接可行。未证明原目录安全、原口受理、同账号其他调用隔离或关闭全部句柄后的持久安全。原发源、独立持有人、受保护路径和索引、实发版本、恢复与独占额度仍由统筹另核 [C1][C14][C15][C16][C17][C18]。

## 验收与前提底单

C9–C11 为范围与源码核实，C12–C14 为目录属性计划、脚本与实见，C15–C18 为实测计划、父子程序与原始输出。均先定后跑，原件保留。C19 取本会话内存命令 p148–160，按用途及节次列明。C20 扫描结果原样见 C21。walk 为单一源码语法树，Get-Acl 只核深度零，创建、句柄复制、写入、子端调用限本次自造样本。其余写入仅本次交付、计划和记录。后续底单生成、扫描、交付和门检另计，未读旧会话或实际日志。没有服务器命令、实收目录或需列查的缺件 [C8][C9][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21]。

SUPERSEDED-OK ssh_log.py 仅作原口审查基线，未执行 [C1][C3]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\WF241_LOCAL_CUSTODY_TEST_20261228.md | d1374d3f0dff7b40e3a4bc658c5a25ad834a502c6ef1c46de09eb97c119fe655
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_WF241_LOCAL_CUSTODY_TEST_20261228.txt | ec465fcf11bc5be2ebb6e693cc314d7430a0521e55830f874c44110272caac03
C3 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\HANDOFF_WF241_CUSTODY_PC_1228.md | 2be3c68f45f27860752fb762da1396b565729a047d6879f2502cc630b39d4b7d
C5 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\WRAPPER38.diff.txt | 40cc8391f32efde3e31f2b7b125576ec664bb56d1c2e1118f431d463713665b1
C6 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\flow38.py | 26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607
C7 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\custody38\records\boundary.txt | fcda9fcf47ec641a870ffc48b383aea2c5f22ccdbd3385f1881a94251cdea040
C8 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C9 | sha | T5\cl1328_wf_origin\custody_probe39\scope_plan.txt | b9f98fa94de584f3afb25e5b93a79f80901fac8595243fdaf968ca861653b56c
C10 | sha | T5\cl1328_wf_origin\custody_probe39\scope.py | acccfdad92db90616d1e7b1407af2220133630bc0415929ace851adc33098880
C11 | sha | T5\cl1328_wf_origin\custody_probe39\records\scope.txt | 886858aabd1c663c510752ea047a079f675e2a4964bb008a1a4faccb4c650f05
C12 | sha | T5\cl1328_wf_origin\custody_probe39\parent_plan.txt | cf2b922b8e94f20264ea9f606a684db8705c914bca86c332f940178b2fe10d93
C13 | sha | T5\cl1328_wf_origin\custody_probe39\parent.ps1 | 4a88555c1f8e010d55e4635d55517f2a25b310f2da533a6f4dd3ace59f87fad3
C14 | sha | T5\cl1328_wf_origin\custody_probe39\records\parent.txt | a38b861b5b2dc43a8d24f72d960015773bd15ab5a2de7ddb8a534e091eba5fe1
C15 | sha | T5\cl1328_wf_origin\custody_probe39\plan39.txt | 45090719295ad9fadb2200a54956c062c181c3a4286ef0b3f4a3ac4834884c84
C16 | sha | T5\cl1328_wf_origin\custody_probe39\handles39.py | 83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a
C17 | sha | T5\cl1328_wf_origin\custody_probe39\child39.py | 4ba08f2d19968cd1852b5e16c53935e56a26988c648fd55d86f100c06a5eb664
C18 | sha | T5\cl1328_wf_origin\custody_probe39\records\handles.txt | c3e3e36fae993a13fe52047498eb80112f5f1375170ff449a7582982824b7e11
C19 | sha | T5\cl1328_wf_origin\custody_probe39\records\commands.tsv | 0bc6c7b99e082727ea5f8c69e32384ef19c7acf5c332914c3fd10378dbf55e77
C20 | sha | T5\cl1328_wf_origin\custody_probe39\scan.py | 088a36a50f01e469040eb21ae97251aca3ad33fbc314cf60ec3cd107a670b4e1
C21 | sha | T5\cl1328_wf_origin\custody_probe39\records\scan.txt | c9518b28d7d0ce9c2a674ded0a52175f06ff7e32891d7f829a03cc84ac201b5a
```
