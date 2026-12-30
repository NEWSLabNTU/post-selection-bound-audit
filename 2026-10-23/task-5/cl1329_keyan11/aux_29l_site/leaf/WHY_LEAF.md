# 本机工具修正记录　仅核叶名 [C3906][C3909][C3911]
Tier 1 - 只处置检查脚本的路径提取。首证与正式软件保留，禁止原域调用 [C1800][C5160]。
Action: none

首出按叶名比较时退出一。只读诊断逐行打印原始值。原计划第十六行要求叶名，模板第六十二与六十四行用 records 下的相对路径。装配器保留该前缀。检查脚本第七十三行收集了整段字符串，没有把相对路径还原成叶名，导致正向叶名比较失配，旧叶名排除也要取相同字段。仅属本机人工验收器取字段，不涉及真实受理前检查、实际输入或计算 [C3904][C3905][C3906][C3909][C3910][C3911][C5414]。

按 E 另目录 leaf，核验脚本改取原目录根，在收集字符串后对以 records/ 开头的 JSON 文件名只去掉该固定前缀。保留原叶名排除、原四个目标名、其余字符串、判断、输入、预期和全部正反项。仅再跑一遍，未到的后项照原计划。首份输出、诊断、差异、新稿与复核输出并列随终交。无现场命令或输出 [C1800][C3906][C3909][C3911]。

```claims
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3904 | sha | T5\cl1329_keyan11\aux_29l_site\bind_abwf_l.py | ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950
C3905 | sha | T5\cl1329_keyan11\aux_29l_site\verify_abwf_l.py | 799492d77e19f7ae3ef0e6d0a55134025610d13c47194042482357007759745b
C3906 | sha | T5\cl1329_keyan11\aux_29l_site\PLAN_ABWF_PC.md | 232da984b992628cd2211ad64dfde16eab2543f53756649cf0c8e2c1196fca4a
C3909 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_abwf_l.txt | 2dfb2d4a04136becb91361bcbf7680e6b4dbd51f6fde6367e643584537fefe52
C3910 | sha | T5\cl1329_keyan11\aux_29l_site\raw_abwf_leaf.py | 620f0a9ed34ce5160a510ff9378f66554cd7b4ea4a1d73d62edaee10db02d887
C3911 | sha | T5\cl1329_keyan11\aux_29l_site\records\raw_abwf_leaf.txt | 72ec3b429ad74deed45100845568209239da15fd1e508db9f4a4437a8a8da75e
C5160 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C5414 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_v2.py | e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66
```
