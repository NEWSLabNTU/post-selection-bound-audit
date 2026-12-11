# Claude full_v2 B1唯一修复轮重审请求

原回复：CLAUDE_FULL_V2_REVIEW_RESPONSE_V1.md，已核对SHA
`70eef9172dd4ac1495cc554f6a005ced4e0659b6bd957111e4fd88f34d941856`。
原审查者Claude Opus5.5 / Anthropic，cross-family，非fresh；原结论BLOCK、只有B1。

用户只授权本轮B1修复及必要runner/gate/plan/request绑定。请给修复后唯一一次重审PASS/BLOCK，记录本次实际身份、家族、freshness和cross-family。若仍BLOCK，执行者停止询问用户，不继续修第二轮。

## 新原件

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `k_read1_common_v3.py` | 8038 | `c5fd67861940a854e06d3ce20fa983d62b1833e9fe4ba7b16cbcaaf750fb782a` |
| `k_read1_gate_v3.py` | 7778 | `837bedea1024aa60ebfe64e31b03816f25c51ff3f9758c613821c4a134f7c918` |
| `k_read1_runner_v3.py` | 12614 | `ee478eceec1ac5bab26aa20806fcb4320ac5769549efd59ba458c7a58b98f943` |
| `verify_read1_d2_certificate_v2.py` | 7182 | `c88590b64dfb4b19f8eed9367afac291988a131dff17bee19b5a4ff37d5974f6` |
| `prepare_read1_B1_round1_v1.py` | 2155 | `2f8e081492f56604f4963db7bf7a909aacc671bc61aa8c19b9b5466131fdf428` |
| `test_read1_B1_real_report_v1.py` | 3876 | `9535e9c74d518b66f5c3663938b9966738637080c588c640d0b7ae7f8e8f888a` |
| `test_k_read1_execution_v3.py` | 17184 | `710fd9e68ff3e2a2edd47fd6ec175050fac01df5bd4849cb14af0f4241e5b80c` |
| `run_tests_B1_round1_v1.ps1` | 337 | `e090ee5ef45a0a8cdb8aaf918d0afcecc3c6515ee97545abb083228c4c3d9197` |
| `B1_ROUND1_TEST_OUTPUT_V1.txt` | 1247 | `12766ecdcc1446cd8a53a98b33566318252eee6bee38e1d3daa0733d20889b44` |
| `READ1_FULL_V2_EXECUTION_REQUEST_V2_B1_ROUND1.md` | 8262 | `22cf0a4c3abb6463d3d7231cdecf0abeefc667803e20cc0d1eabe6b0caa53a98` |
| `FULL_V2_B1_ROUND1_REPORT_V1.md` | 4624 | `2d66122d7a7f312e45f6bd1e0027e70ff46aef8c29ce2d3e1b248b4d545e6257` |
| `FULL_V2_B1_ROUND1/full_v2_read_plan_v3.json` | 3342 | `e2241e1d118c93b717a32f7ff2ab18eab981ef351a3541dd3089002e5d9a6494` |
| `FULL_V2_B1_ROUND1/full_v2_upload_plan_v3.json` | 3344 | `eca45c85ff8cba45ceaa3f4bb6ef011600fe88470642429de5ef619ca7a2d072` |
| `FULL_V2_B1_ROUND1/sanity_certificate_action_v1.json` | 1669 | `0d1373a4a9a11441bde80efe0dd804e672fe03b1ca193460e532e068f4ec8a8a` |
| `FULL_V2_B1_ROUND1/sanity_certificate_v1.json` | 2158 | `418365a02e09f8ff1571a5ca840d51b0eaeee3649554d0bb959cf4a0c81d8a42` |

## B1核对

- checker v2是否确实调用固定SHA filter v4（`995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3`）的已批准_nearest_grid，既不是自写近似，也不是改filter规则。
- 每父数量相等；D2网格到certificate理想网格完整一一对应；该父偏移唯一且|offset|严格<150000µs；非null anchor相对该条映射理想网格也严格<150000µs。逐父记录偏移，并保留逐行原提取器网格/原anchor/映射结果，不改输入。
- 5秒错位可能造成重复映射，是否仍明确exit4而不是被格式检查提前误分为exit2；偏移不唯一与恰好150ms是否也exit4。
- runner/gate v3是否两次强制调用checker v2，plan chain SHA是否重绑；exit3及同时网格不符时的独立验收记录是否仍保留。原spec、4500秒、root/entry/上传白名单、远端reader与controller、负载/共存/一次性/回传/close优先门禁不改。

## 必须复跑的真实证据

`run_tests_B1_round1_v1.ps1`固定Python3.9.13 -I -B。本轮已实际exit0：

1. 真实试跑报告 `../KR1/k_read1_sur/ATTEMPT1/report.json`（相对本目录应使用父目录下KR1），SHA `2543bd6bba311bfbf97d7bd55afa689af8c9fdc313be93f080846bb3f0d10826`，通过真实checker v2 CLI为MATCH。四父偏移182/49926/49743/49944µs；最大anchor差51543µs。
2. 三个指定副本：某网格+5秒、偏移不唯一、偏移≥150ms，真实CLI全部exit4。额外anchor恰好150ms也exit4。各副本与原报告运行前后SHA不变。
3. 执行链10/10回归通过；只在SSH Popen替换，所有新测试证据写test-evidence。全量307父合成几何checker CLI正/负例也通过。

已存本轮首次证据：local_engineering_batch3/test-evidence/read1_B1_cbe00db8，含CASE_SUMMARY和各例stdout/stderr。复跑会另建唯一test-evidence目录，不覆盖原件。

## 不在本轮范围

builder、D1 adapter、组装器按理想网格键对齐的发现与Claude实现解释已登记tracker，明确在读取二/组装前另行交付。本轮没有改这些工具；请勿把它列作当前修复轮未完成的代码范围，也勿视为已经修复。

## 输出及边界

请逐项写B1 CLOSED/OPEN、唯一PASS/BLOCK、blocking/non-blocking、实际命令/退出码和身份。只读审查本地原件、可复跑本地已存报告/合成测试；不连接服务器、不读DB/数组/排除文件、不改真实policy或初始化条目，不用GPU，不运行K/A4/训练。真实policy仍为`046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5`。
