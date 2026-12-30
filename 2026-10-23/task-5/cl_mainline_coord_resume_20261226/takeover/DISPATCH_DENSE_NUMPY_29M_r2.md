# 29M　DenseTNT 本机依赖接入 [C5556][C4038]
Tier 1 - 原两次失败保留，计算时仍禁止外部访问 [C5722][C5723]。
Action: none
台北 2026-12-29 12:49。准原岗在原程序、守卫、输入、核验与判据不改的前提下接续人工造数验收。C5722 表明 NumPy 从 quantile 到 unique 的首次调用触发 numpy.ma 软件导入，原审计钩子阻止 open。原路径保持停止，未通过。旧环境与另备的本机 3.12.14 环境分列。未见真值或其他资料读取依据 [C13][C1800][C4038][C5556][C5712][C5713][C5720][C5721][C5722][C5723][C5724]。
按原两技能 07 和 v4，先第零步。仅在原岗 p12_29m 下另建 numpy_init_01，留原异常和差异。先建独立软件加载段，明确在原验收前装入本环境的 numpy.ma，核模块版本与位置及原 verify_m.py 不变。仅限加载该依赖，不先调用目标计算、不预取业务对象。原验证包括全部钩子、纯计算边界、输入、原路执行、49 个拒绝用例与期望全部保持。启动前写明计划、命令、首件摘要和比较范围，按原单本机接续一次。不得放宽守卫或消除审计，不碰站点和真实材料。已在做的不重复，意外停报并保留。原实账接入另令 [C27][C1800][C5556][C5557][C5712][C5713][C5720][C5721][C5722]。


第一稿漏列两次失败记录的替代关系，被文证程序拒绝。本次仅补明来源与作用 [C5726][C5727]。
SUPERSEDED-OK check_m.post 只证明 3.9 首失败，后一次 3.12 的失败由 check_m_special.post 独立记录，均未过 [C5722][C5723]。
SUPERSEDED-OK DISPATCH_DENSE_NUMPY_29M.md 仅作首次拒绝依据，不用作发令 [C5726][C5727]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5556 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_NDP_DENSE_ADAPTERS_29M.md | dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a
C5557 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_NDP_DENSE_ADAPTERS_29M.txt | d88804eb81760a6c0829665c67e1bbefa63b0ae0d20d2fbf51fe8dd30c0ea3cb
C5712 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_dt_runtime_29m\stage.py | c9861edf1dd978c53562f1da85f325b58347a13a0742c7d5bad5fdfb5e1de0f8
C5713 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\runtime_dt29m.txt | efdbdbfc003d04444c3664ed224b6bc0fad7074d5fb8fc0e5d3e9a8fd9346d7d
C5720 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\verify_m.py | c3279501f6535ffe65fdb4d6b1e4e7d0bfb2b0a612d15e70c8c519c2226ba4e3
C5721 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\accept_m.plan | 0bc18e6e0d6a60817b7340c1e1829c2e2c6ddee70bc8a458eabccf5568b4f340
C5722 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\records\check_m_special.post | 5077d13171a9613434b70a88be7e7ce9c3e9bcad5674d9d99fb950a198434140
C5723 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\records\check_m.post | 67176cda8b572abc25c5f1386e9e58cf192534229024814621d18ea8124326a0
C5724 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\records\runtime_m.post | edca6ba07383b0ab08dfb781269a208a13dfb3d6eef38cd3e427a91c8e339d8a
C5726 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DENSE_NUMPY_29M.md | 7f89b160729520e1decf5cea98906453fd0c59fbc7fa1a7bd93039ad60031c1d
C5727 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\dtinit_first_29m.txt | 7c1b516f207b804900f79b4e5bde65607c9f44480340862382ec6e417d9a42ce
```
