# P09 本机确认字段更正 [C4336][C4339]
Tier 1 - 确认与读取分别计，工程候选只准本机修正 [C4310][C4311]。
Action: none
台北 2026-12-29 10:03。统筹核原失败，原四个用途、共十六次取样和未提前确认的观察保留。父端确认未通过。C4334 第 80 行从 Receipt 误取了 Binding 字段。C211 构造和 C4339 原定义的第三、四项分别是 package_sha、key_sha。其余五项及真实顺序、身份与独立来源均不变 [C4334][C4335][C4336][C4337][C4339][C211]。
CL812 原岗接本机工程修正。留首件、首错、差异，先记录核对两端类型与绑定依据，再在 next 同级另版或其下新目录，适配原字段，维持原计划和预期，改用新的合成落点，先固定摘要再跑完原正反例。旧失败不抹去，不把读出当作验收，不变更原父件、写端、真实登记、许可或规则。依原第 2 条、第 07 版两技能、v4 全文和第零步，交新证、扫描和相邻回执。工程可直接按此接续，遇原保护边界停。不得接站、接实件、真值或评分 [C4338][C4334][C4335][C4336][C4337][C4339][C4310][C4038][C13][C27][C1800]。
SUPERSEDED-OK parent.py 此处只认 C4335 显式指定的原父端类型及 C4339 所在目录，其他同名不适用 [C4335][C4339]。
SUPERSEDED-OK first.txt 原派单首轮被同名前缀拦下。首跑标准输出与错误流为同次互补证据，需同时保留 [C4337][C4336][C4341]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C211 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_PRIMARY_29I.md | e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31
C4311 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NEXT_PRIMARY_29I.txt | 80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3
C4334 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\next\supply29i.py | ca4ad19714031b96ea14b558bb4e36e03bb0ca9cd6758bb750441bd24c534cdb
C4335 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\next\check_supply.py | 190b22c9bc14c9f80d2078f945f2c615ef8282faec90e3ed08bb75b8fefdd3df
C4336 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\next\records\first_stderr.txt | 5a31a91462a4985af579542e0c0e48e369757b5b95365d93591d05411fadb082
C4337 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\next\records\first.txt | 8c24b4187b0169fc53b5d488e213e1a4755c8feec57ca2634639e0a95765a978
C4338 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\next\PLAN_SUPPLY.txt | 45ac235fec209f1f4fac2265d34d2491ca655ee129665a92a6e8adcc4ccb11ff
C4339 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\parent.py | 0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd
C4341 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\reader_review_first29i.txt | 0787c979b08d279ebf66dbd3087535a7a8213a9347fdf1180006b6ff14eb547c
```
