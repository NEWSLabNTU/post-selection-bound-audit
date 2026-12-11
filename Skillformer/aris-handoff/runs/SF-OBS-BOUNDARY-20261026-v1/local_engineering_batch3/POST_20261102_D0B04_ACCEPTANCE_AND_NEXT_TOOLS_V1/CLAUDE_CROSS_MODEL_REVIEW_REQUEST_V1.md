# Claude 跨模型复审请求：d0b04 验收 v4 与下一轮本地工具

请对本包做一次跨模型只读代码复审。作者是 Codex。请在回复中如实写明：模型/提供方、是否 fresh 会话、是否运行了测试或读取了已存工程记录。

## 固定输入

- 合同：`SF-OBS-BOUNDARY-20261026-v1`。
- review manifest：
  `REVIEW_INPUT_MANIFEST_V1.json`，SHA-256
  `6aec51230649ada1b01cb70f46dd78657c20a7ba1e0bf15042f017ecef57d013`。
- 实现与测试报告：
  `LOCAL_IMPLEMENTATION_AND_TEST_REPORT_V1.md`，SHA-256
  `7b0288b336d552f11eb126e6348c01600c5fc79c0d2a464602d671be58f92421`。
- 最终本地测试证据：`LOCAL_SYNTHETIC_TEST_ATTEMPT6/`，22/22 PASS，三个测试进程 exit 0。
- 真实 policy 预期 SHA-256：
  `9d2dcd1fbe26678778799d766cbf1b6ee2e703f72b1f964de697fedb2b355f2a`；本轮不允许修改它。

请先核对 manifest 中每个文件的 SHA，再审代码和证据。

## 必审问题

1. **d0b04 验收器 v4**：确认相对 v3 的唯一语义变化确实只是“计划工具父日志列表 vs runtime 父日志列表”改为无序、无重复的精确集合相等；缺/多/重复都会拒绝；plan、summary、events、runtime jobs、accepted parents 的实际运行顺序仍严格比较；其他 v3 检查没有回退。
2. **d0b04 真实证据**：确认 v4 对未改写的 d0b04 本地证据给出工程验收通过是合理的；这还不能自动登记 `record-result`，也不是科学结论。
3. **未来 bundle 字典序**：确认 builder v5 只对副本做字典序排序并拒绝重复，后续真实 preparer 固定使用它，没有改变其他 builder v4 行为。
4. **1 MiB 上限**：确认 runner v4 只提高控制脚本的 SSH stdin 传输上限，不改变 load、内存、PSI、读盘、rchar、输出、墙钟或实验资源门槛。
5. **bundle verifier**：确认它按真实 driver/worker 逻辑核对 worker request、`expected_extraction_argv`、rchar 公式、工具 SHA、唯一空 CUDA token、控制文件字节/绑定、路径长度、父日志角色/账本状态和 cutoff；任一失败返回非零。请指出任何仍可能让错误 bundle 通过的当前路径。
6. **可重复时钟测量**：确认每次新 entry/新目录、目录不可复用、init/open/close/result fail-closed；真实 gate/runner/driver 的测试只替换最终 SSH `Popen`。不得把本地 PASS 写成服务器动作已可执行。
7. **A 验收器**：确认 records+exclusions=extractor grid、inputs-only/no-targets、receipt 对 `A_future_read=false` 与固定 extractor v5 的绑定。特别核对方法披露没有把未来时间戳元数据误写成未读；确认“无 targets”证据边界写得足够准确。
8. **首个 D0 metadata receipt**：确认固定父日志、四项 preflight、首次写入边界、三个固定控制文件、包装链、完整输出解析、timeout 和 gate 的一尝试/全锁语义；测试中只替换最终 SSH 创建点。请检查请求 v2 与 runner/gate/init 的 SHA 是否一致。
9. **测试和历史**：确认缺/多/重复、CUDA、路径、A 负例、时钟目录/占用负例、metadata 固定 init/释放负例足够覆盖本轮改动；旧失败证据被保留，没有把替身边界写成真实服务器运行。

## 严格边界

- 不连接服务器，不读取 DB、地图、mini、数值数组或另一主线文件；不使用 GPU。
- 不修改任何代码、证据、真实 policy 或 d0b04 文件；发现问题只报告。
- 不运行任何 SSH、server runner 或安装命令。
- 可以只读本包及 manifest 明确列出的本地源码/已存工程 JSON，并可在 policy 副本或临时目录中重跑纯本地测试。
- 本请求不授权 d0b04 `record-result`、下一批、时钟重测、A、首个 D0 metadata、K、A4 或训练。

## 输出格式

请给出：

1. `VERDICT: PASS` 或 `VERDICT: BLOCK`；
2. blocking findings（文件、行/函数、可复现依据、最小修复）；
3. non-blocking findings；
4. 对上述 1–9 项逐项结论；
5. reviewer identity、family、fresh/non-fresh、实际运行的命令/检查、实际读取的已存工程记录范围；
6. 明确说明：若 PASS，只是本轮本地工程包可进入用户决定，不是服务器授权或科学结论。

