# Claude 跨模型复审请求：D0/V0 rchar + 账本/导入/验收联合包

请做一次只读跨模型代码与方法复审，给出总体 `PASS` 或 `BLOCK`，并按
rchar、全量账本/合并、首个 D0 导入、批次验收器四部分分列 blocking /
non-blocking。请如实记录审查者身份、模型家族和会话是否 fresh。

## 1. 范围与禁止事项

只读本地代码、设计、已保存 JSON/CSV 身份证据和合成测试日志。不改任何
文件，不连接服务器/网络，不读真实或 mini DB/地图/数组，不运行 loader/GPU/
模型，不改 policy/tracker/AMENDMENT，不生成或执行服务器请求。

即使复审 PASS，也只表示候选包可交用户决定；不自动采用 `12 MiB`、不修改
生产工具、不解锁 calib04，不授权首个 D0 导入、全量批次或训练。

## 2. 用户现行决定

`aris-handoff/AMENDMENT_REQUEST.md` 末节已记：

1. D0/V0 全量不等 A；
2. 用 7 个已有 D0/V0 点提出 rchar 记录数项建议值，只改 rchar，物理读/I/O
   门槛不变；
3. A 保守性只是待核对预期；
4. rchar、全量账本/合并、首个 D0 导入、验收脚本合并为一个 Claude 复审包；
5. 复审前一律是未复审、未解锁、不可用。

## 3. 新文件及 SHA-256

1. `rchar_formula_v3_candidate.py`  
   `0569bf7a2ee008ecfa1835183bc4d68fb7a9e14fd24ee3fcfce20ae651b3a804`
2. `RCHAR_SEVEN_POINT_COEFFICIENT_INPUT_V1.json`  
   `15e202c619a5480fba99fdddb453f4885a27cbf6166d44a124f8a314d611738d`
3. `test_rchar_formula_v3_candidate.py`  
   `feef0bb58f8371900d105cff0169dbba76478d1b2f0909222eda29f03fa1d1c8`
4. `validate_full_batch_acceptance_v1.py`  
   `4cabf43f5fe75bc8773deb7222ae0f700371f7ae8ddee69a73be6d6254b4f310`
5. `test_validate_full_batch_acceptance_v1.py`  
   `46e42c8915d86a5e594bad1f2413ed1572dae2be549930378c4e1ee4e7bc164f`
6. `D0V0_RCHAR_LEDGER_ACCEPTANCE_DESIGN_V1.md`  
   `069a1d5e27643418bb53b8079c304c9a441aa31381c4639f52c3e99db2d3f319`
7. `LOCAL_PREPARATION_REPORT_20261101.md`  
   `168a3d8469f06ef4c1a0fd354b7890ffa7084332b73783a27487f168c7c00394`

## 4. 必审的已有全量账本/导入包

目录：
`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1/`

- `formal_full_batch_ledger_plan_v1.py`  
  `92d2d3b6ce263af1d979c4290051f1bf31aca71b2869be00026e13c887c1ccd5`
- `prepare_first_d0_import_v1.py`  
  `526f5783fb685ec3fd64472cc1cc57d50d6daa133d252929de8c3159402120fe`
- `test_full_batch_ledger_import_v1.py`  
  `1d57be0a8faa8bdab016a3c136a41591f69e294d7330c35f8fa5649f639af00c`
- `FULL_BATCH_LEDGER_AND_FIRST_D0_IMPORT_DESIGN_V1.md`  
  `8bb7e9fa5f4256450b3ffdc2c872a1310c613e30295aa052f1d9797158debb9a`
- `LOCAL_COMPLETION_REPORT_V1.md`  
  `0b1cbc4d8bc9e8e8bf809e801ff5fd127bd5aa4ec432e455992897f7b36ea2ff`
- `FIRST_D0_IMPORT_LOCAL_JSON_SPEC_V1.json`  
  `e5222bf44af20a14dcb15d4ea7982dc52bc9ae72238bb4077286e47b9553e4bb`

生产依赖：

- `formal_extraction_ledger_v2.py`
  `e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5`
- `formal_parent_receipt_v2.py`
  `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357`
- `formal_parent_receipt_v3.py`
  `8fe86a592f8b5eb5d4ab68d8192c5ef8b6cfc6b20d33114fc4d6cbbf6b95beab`
- 当前 driver v11 / worker v11 / supervisor v9 只作“尚未接入候选公式”的边界对照，
  本包没有修改它们。

## 5. 最终测试证据

`LOCAL_SYNTHETIC_TEST_ATTEMPT3/summary.json` SHA-256：
`429824f45111f57a74f7b6488675ef7dd5d282360af9376d532d9b88793ee6e0`。

Windows Python 3.9.13，三组 exit 0：

- rchar v3 8/8，stderr SHA
  `144d95b9c396bd2ae4c8ac66850612b5cc9ad868de432a64ab333caaef07c9f0`；
- 账本/首个 D0 导入 8/8，stderr SHA
  `0ee06afa5200c10369dbb28c928a01685b5ca5f8d50d152694a0ccc0064537e7`；
- 批次验收器 7/7，stderr SHA
  `f7b01b8195940b3e39a35e331b5076a11c6d88e5131537804828608245f436de`。

`ATTEMPT1` 原样保留：唯一失败是负向测试夹具把额外父日志 receipt 误放入
待验收列表，从而被更早的列表门禁拒绝；只修夹具后 `ATTEMPT2` 23/23 PASS。
验收成功报告随后增加 spec SHA 与完整 receipt bindings，所以又用新封套跑了最终
`ATTEMPT3`；不覆盖前两次。

## 6. 必查问题

### A. rchar

1. `12 MiB` 是否确实由七点最大 `ceil(rchar/records)` 向上取整 MiB 得出，
   七份请求的 `max_records` 和 SHA 是否都被真实回读核对？
2. 把总 rchar/record（含固定成本）作为额外记录项、再叠加原基线，是否作为
   一个粗糙保守的七点建议可接受？如不可接受，请标 blocking 并说明所需的最小
   重新定义，不要自行修改系数。
3. 是否明确绑定运行前 `max_records`，没有用运行后结果选预算？
4. 是否确实未接入生产，且物理读公式和 I/O 门槛完全不变？
5. 是否如实披露七点局限、大幅额外余量及 A 保守性尚未证明？

### B. 全量 plan 与 ledger 合并

1. plan validator 是否强制未验收全集被调度或明示 deferred，拒绝重复/漏排/已非
   `NOT_STARTED`？
2. reconcile 是否只允许 same-head 或 ancestor→descendant 快进，对分叉失败关闭？
3. 计划/合并工具是否不写 ledger，不能被误当为执行器？

### C. 首个 D0 导入

1. JSON-only readiness 是否严格不打开数组和非 JSON 内容，只锁定其身份？
2. 是否正确固定旧 supervisor v4 schema 因而未误用 receipt v3，并把服务器 receipt-v2
   生成/回读以及 ledger 转换保留为新授权？
3. 是否有任何文字把 readiness 误写成已导入或可自动消费？

### D. 批次验收器

1. 是否锁定了 plan tool/spec、ledger/receipt tool、pre/post heads 与每个 receipt？
2. 是否强制当前批是 plan 的下一批，并严格验证每父日志恰好两个连续转换、
   attempt/request/policy/receipt 绑定一致、非本父日志 entry 不变？
3. 这些检查能否防止 post head 夹带本批之外的转换、分叉或替换过的 receipt？
4. 所有可预期失败是否使 CLI 返回非零、不写新报告、不覆盖旧输出？
5. 请检查是否还有能把局部证据误写为整批 PASS 的结构性缺口。

请在最终结论中明确：本包即使 PASS 也仍然是“可交用户决定的候选”，不是
生产已解锁。
