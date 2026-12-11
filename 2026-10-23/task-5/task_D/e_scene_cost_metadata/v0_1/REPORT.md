# Task D：E pilot32 场景逐文件成本补证（v0.1）

状态：**PASS**  
远端只读窗口起点：2026-10-23 22:16:16 +08:00  
SSH 工作：**已结束；不再需要实验室 VPN。**

## 结论

- 32/32 个锁定 pilot 场景均在 `dataset_mapping.pkl` 与 `dataset_summary.pkl` 中一一存在，身份、C-bound 行和物理文件唯一对应。
- 32 个场景文件合计：逻辑字节 `112,391,402 B`，分配字节 `112,455,680 B`。
- 索引与 production manifest：逻辑字节 `174,127 B`，分配字节 `184,320 B`。
- 7 个固定目录本身：`28,672 B` 分配字节。
- 转换期间生成并保留的 Matplotlib 字体缓存 `.runtime/mpl/fontlist-v390.json`：逻辑字节 `734,729 B`，分配字节 `737,280 B`。
- 完整对账：`112,455,680 + 184,320 + 28,672 + 737,280 = 113,405,952 B`，与已报告的退出后场景树实际占用完全一致，差额 `0 B`。
- 账本注册提交为 `113,414,144 B`；进程退出后实际树减少 `8,192 B`。这是已记录的清理差，不是场景文件遗漏。

## 命名与身份映射

用户描述中的目标名为 `sd_nuplan_v1.1_<actual_anchor_token>.pkl`，但现有生产入口的真实文件名使用 `start_token`。按 `actual_anchor_token` 直接 `stat` 的 32 个路径均不存在；没有将失败路径当作缺失产物。

本报告采用实际证据链：

`Task A pilot32 (recording_id, actual_anchor_timestamp_us, actual_anchor_token)`  
→ `task_E_32.cbound.json` 同一身份的 `start_token`  
→ `dataset_mapping.pkl` / `dataset_summary.pkl` 的真实文件键  
→ 对应物理文件的 `st_size`、`st_blocks`。

逐锚点表 `SCENE_FILE_COSTS.csv` 同时保留 `actual_anchor_token`、`start_token`、身份键、Q1–Q4 分层、两个模型的预测 target 数以及场景逻辑/分配字节，可直接交给 E 按已锁分层加权。

## 分层原始小计（未做总体加权）

| 成本层 | 锚点数 | 场景分配字节合计 | 每锚点平均分配字节 |
|---|---:|---:|---:|
| Q1 | 8 | 18,632,704 | 2,329,088 |
| Q2 | 8 | 30,081,024 | 3,760,128 |
| Q3 | 8 | 29,597,696 | 3,699,712 |
| Q4 | 8 | 34,144,256 | 4,268,032 |

本表仅是 32 个已锁样本的分层原始成本，不替代 E 的分层人口加权或最终预算判断。

## 证据与哈希

- Task A pilot32：SHA-256 `6a655d3ab18a30b61caba0b6da62f094967c2e6adf542c759c4c13133d30c77e`。
- C-bound list：SHA-256 `f9ae63b0314e5d6692a43ffad96702d6291de69e60d0f6898b047d6c6cf90493`。
- `dataset_mapping.pkl`：SHA-256 `a51b16335b3fecb59e179def174f0a987f3c55e3b575d75f9f7f504dd532e264`。
- `dataset_summary.pkl`：SHA-256 `4eee9fbe20e7efc7f26f563f37e8aad3d7f0d7cfa4efd11a638a5812892157d6`。
- `production_manifest.json`：SHA-256 `7a9628c1b1b83975f9661b863be8ba8412b630cb2d1886abc5b8333e1549e513`。
- `MAPPING_EVIDENCE.json` 只保留 32 个索引键、映射子目录、manifest 绑定和四个必要身份字段；没有复制场景或 pickle payload。
- `REMOTE_EXPLICIT_STAT.csv` 是 32 个真实场景文件、两索引、manifest、7 个固定目录和 1 个已定位缓存文件的显式 `stat` 结果，没有递归扫描。

## 安全边界

- 首个服务器命令为 `nvidia-smi`；GPU 利用率 0%，未使用 GPU。
- 未读取 confirmation/sealed20，未读取场景 pickle 内容，未重跑转换。
- 未修改服务器文件、账本、配置或进程；未释放 HELD，未停止 scheduler。
- 并行复制索引 pickle 的请求被本地安全审查拒绝；其中 `dataset_mapping.pkl` 曾在拒绝返回前短暂落到本轮新目录，随后已删除且不纳入交付。最终仅保留服务器端提取的裁剪键与身份映射证据。
- 一次递归树元数据请求被拒绝且未执行；最终仅对明确列举的路径逐项 `stat`。

