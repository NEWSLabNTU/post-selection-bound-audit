# CONVERTER_BINDING：CL173 标签转换器与 v1.1 读表入口的文件绑定

- 状态：转换器已测试，**未冻结**；v1.1 已写、已测，**未冻结**（补充派发 01 第 3 条：冻结由用户裁定后另记）。
- 日期：2026-11-14（UTC+08:00）。依据：`PROMPT_CL173_label_converter.md`（ee841887…ba9）与补充派发 01；冻结记录 `FREEZE_RECORD_v1.md`（6b5529f0…cf0c）。
- 241 部署：转换器 `/home/thsxw/cl131/cl173_converter/code/`（部署 tar `d9278b1f5df271d11231f561969c9dcbada8707f5276c8fe89d21fbd642005be`）；v1.1 `/home/thsxw/cl131/policy_pipeline_v1_1/code/`（部署 tar `6b221b65b5ef6a2a8ff8da89ea0921e88c694f8c03fbc4427de988fd235d435f`）。

## 1. 转换器（`code/cl173/`）

| 文件 | 作用 | SHA-256 |
|---|---|---|
| `cl173/convert.py` | 一颗种子的打分输出 + CL169 store → 系统切片 | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233 |
| `cl173/assemble.py` | 三份切片 → 冻结格式的标签表（含切片校验 `validate_slice`） | abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1 |
| `cl173/common.py` | 常量（含 `REAL_MARKER`）与工具函数 | 429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50 |
| `cl173/__init__.py` | 空 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

只用于测试（不参与真实转换）：

| 文件 | 作用 | SHA-256 |
|---|---|---|
| `cl173/checks.py` | 测试 2：真实切片的与策略无关的核对（独立代码路径） | 15c1cc6eb9fb24eabef219e8360a9b5c6875a155921376e08c0a8c9fbaa2c66a |
| `cl173/reverse.py` | 测试 1：由 CL162 合成表反向写出打分格式与 store | 55ac1f08e8904384e23bf9ed5b6ba04712c6b7f037d029b7894996f21f6788ca |
| `cl173/test1_compare.py` | 测试 1 的比较 | a1679cdcf46ab34c851c8d186e8142daa25f05b300afb7a483e103a66e396ee2 |
| `cl173/v11_fullscale.py` | v1.1 读表入口的全规模测试（合成内容） | f61037602d68703cdebd324d90c00a17a00c0a4d1d02807d52fcd48296e833f6 |
| `tests/test_cl173.py` | 18 项单元测试 | 8dbd4d99d0d936c0a326cd1ca06e8744f0ad189c60ca4d84811a2498337ea80d |
| `tests/__init__.py` | 空 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

运行环境（241）：Python 3.10.22、numpy 2.2.6（`unitraj_cu128` 环境），只用 CPU。

## 2. v1.1（相对冻结的 v1.0，只改 `cl162/labels.py`）

| 文件 | v1.0 | v1.1 |
|---|---|---|
| `cl162/labels.py` | 3580845ffb739555b9db9e213a46107e9347e24b53e0d914bc15d68181ab2f5d | **20be73b6192c2d95dfcdb4c490db7c0311b463cbbb41e101902bdeb3142dc2fc** |
| 其余 25 个文件 | 逐字节相同（`v1_1/FILE_SHA_v1_0_vs_v1_1.txt`；241 上 `cmp` 逐文件核对，只有 `labels.py` 不同） | 同左 |

完整差异：`v1_1/DIFF_v1_0_to_v1_1.patch`。

## 3. 绑定的输入（转换时以 `--expect-*` 强制核对）

| 种子 | 系统 | `actions.csv` | `windows.csv` | store（CL169） |
|---|---|---|---|---|
| 2 | 20261007 | c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be | 01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe | b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65 |
| 3 | 20261008 | 1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884 | 7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736 | 75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0 |

共同输入：cache_v2 `HEADER.json` b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002；特征表 `MANIFEST.json` 9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed；账本 `HEADER.json`（只用于核对）种子 2 26583fe3…192e、种子 3 9657d50f…6f42。
