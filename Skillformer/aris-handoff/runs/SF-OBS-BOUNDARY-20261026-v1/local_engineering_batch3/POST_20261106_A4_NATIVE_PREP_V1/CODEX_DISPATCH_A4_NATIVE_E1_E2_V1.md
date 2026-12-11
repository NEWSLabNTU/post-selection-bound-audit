# 派发：A4 第二阶段执行前的工具改动 E1、E2（只在本地进行）

依据：`CLAUDE_A4_NATIVE_PREP_REVIEW_RESPONSE_V1.md` 中 “E1、E2” 两节。按第 2 级规则只修一轮，修完交 Claude 复审；如果仍有 BLOCK，就停下来交给用户。

1. 按 E1、E2 的要求新建 common v5、remote v5、runner v5、gate v5，旧版本保留不动，每个文件都附 diff。stage v6、calibration v4、boundary v5、run v5 一律不改。
2. 把用户在下方确定的资源限额填入 native plan 和 task 草案，重新生成草案，并检查路径规则（V3.2 的 (i)(ii)(iii)）。如果动作链的 SHA 有变，静态包的 31 项也要随之更新，新包命名为 `a4_native_bundle_20261106_v2`。
3. 测试：跑通 E2 白名单的 4 个用例；在 policy 副本上用真实 gate/runner 依次走 upload → raw（回传合成的 44 MiB 封套，并通过真实验收）→ output_only；真实 v6 preflight 两臂都要 PASS；旧的测试套件全部回归；真实 policy 前后保持不变。
4. 交付 `A4_NATIVE_E1_E2_DELIVERY_REQUEST_V1.md`。

禁止：连接服务器、查询服务器 GPU、启动任务；改动训练代码或任何科学参数；释放 `read2-final-20261105-hold`；冻结 U。

## 用户确定的资源限额（2026-11-06）

用户原文："7168
其他没意见"。对应的选择：显存上限 7168 MiB（选项为 7168 或 8192）；其余项接受 Claude 的建议。

每臂（raw 和 output_only 两臂相同）：
- `gpu_memory_cap_mib = 7168`：启动检查要求 free ≥ 9,216 MiB。
- `seconds = 36000`。
- `output_bytes = 46137344`（44 MiB）。
- `return_bytes = 62914560`（60 MiB）。
