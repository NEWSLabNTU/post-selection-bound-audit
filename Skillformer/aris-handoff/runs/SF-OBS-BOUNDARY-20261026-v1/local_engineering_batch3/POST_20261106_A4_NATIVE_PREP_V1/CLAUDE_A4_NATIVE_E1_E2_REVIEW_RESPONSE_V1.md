VERDICT: BLOCK（1 项，源于 Claude 给出的 E2 规格有误；Codex 的实现忠实于该规格）

## B1：E2 白名单的首行正则缺少 PyTorch 实际输出的尾缀

本机 torch 2.7.1+cu128 实际输出的告警首行（见 `test-evidence/…/warnings/observed_suffix/stderr.bin`）如下：

```
/…/torch/nn/modules/transformer.py:505: UserWarning: The PyTorch API of nested tensors is in prototype stage and will change in the near future. (Triggered internally at /pytorch/aten/src/ATen/NestedTensorImpl.cpp:178.)
  output = torch._nested_tensor_from_mask(
```

我在 E2 中规定首行以 `near future\.$` 结尾，这条告警因此不会被白名单接受。服务器上的 torch 版本相同，大概率输出同样的告警，结果会是训练跑完、exit 0，却仍被判为失败。按现状执行，失败几乎是确定的。

**最小修复（只改 remote 的一个正则，其余不动）：** `NESTED_WARNING` 在 `future\.` 之后增加一个可选尾缀：

```
( \(Triggered internally at [^()\x00-\x1f\x7f]*/aten/src/ATen/NestedTensorImpl\.cpp:[0-9]+\.\))?
```

修复后的测试要求：
- 带该尾缀的实际告警，配合 exit 0：PASS，且保留 stderr；
- 尾缀中的文件名改成其他 `.cpp`：拒绝；
- 尾缀后再追加其他文字：拒绝；
- 原有 4 个用例和两对或三对告警行的情况：结果不变。

只新建 `a4_action_remote_v6.py`（以及 runner 中只改导入的那一版）。动作链 SHA 变化后需要重绑草案；静态包 31 项不受影响，因为 remote 代码由 runner 传输，不在静态包内。

## 已核对，无问题

- manifest 与 SHA 均与请求一致。真实 policy `49a6a18a…` 前后不变，预注册 `d9d617a7…`。
- E1：编译上限改为 48 MiB，return 上限仍为 64 MiB。raw 合成封套正好 46,137,344 B，checkpoint、provenance 和 completion 三件产物共 34,599,377 B，全部回传并通过真实验收。
- E2 的保存方式：原 stderr 文件保留；成功封套中带上原始字节、长度和 SHA；runner 存为 `RETURNED/task_stderr.bin`，并在 summary 中登记，record-result 时复核。SSH 传输层的 stderr 仍要求为空。
- 资源限额与用户的决定一致：cap 7168，即启动时空闲显存至少 9,216 MiB；36,000 s；44 MiB / 60 MiB。
- native v2 静态包与 v1 相比只有 `phase_plan.json` 不同。V3.2 的 (i)(ii)(iii) 路径规则已逐项核对。两臂 v6 preflight 通过，6 个篡改用例都被拒绝。13 个旧套件通过。

## 流程说明

这一轮已经是 E1/E2 的唯一修复轮。按约定，仍然 BLOCK 就要交给用户决定是否再修一轮。这一项的根源在我写的规格，修复范围也很小，我建议批准再修这一轮。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；会话不是 fresh；只读了本地文件。
