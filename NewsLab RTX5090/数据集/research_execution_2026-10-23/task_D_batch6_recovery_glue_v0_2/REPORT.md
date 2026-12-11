# 固定恢复接合 v0.2：常规 dispatcher 的总计划绑定冲突

状态：`BLOCKED_REGULAR_C_EXTERNAL_AUTHORITY_AND_FINAL_PLAN_SHA`。只完成本机输入核验与实际调用路径检查；未完成 glue 实现或 A–G 测试，不是生产 PASS。

## 新输入已核验

- E `task_E_batch6_recovery_approval_v0_1/SHA256SUMS.txt` 登记的 19 个文件全部完整 SHA 匹配。
- C `task_C_batch6_external_approval_v0_1/SHA256SUMS.txt` 登记的 30 个文件全部完整 SHA 匹配。
- C HANDOFF 完整 SHA 与父会话指定值相同：`792db4f85ce89205846d4aa1eb732895dec4660ee65ac370f0d66d7c7969e913`。
- E 新共享授权模块完整 SHA 与指定值相同：`e225a9439b8160b5212aa09df56e068a6d575158cc182a85b1cb909b640be304`。
- E 原生 writer 的 FORMAL_PLAN_SHA 仍是 `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`，与已有冻结正式计划登记一致。这是源码绑定核对，不是本轮运行 E 原生预处理。

v0.1 所报 E 恢复范围缺口已由新模块补上；C 新 index-only 也已具备最终 D 总计划与外部批准接线。本次阻塞是恢复后的常规第 0007–0020 批，不是这两项未交付。

## 不能同时满足的三项现有代码约束

### 1. C 常规 dispatcher 仍要求计划内部授权为 true

`task_C_batch6_external_approval_v0_1/code/recording_dispatcher.py:160–164`：

```python
if mode == "PRODUCTION":
    if font_policy is None:
        raise DispatchRejected("production SDK requires explicit verified font helper policy")
    if plan.get("authorization", {}).get("production") is not True or plan["authorization"].get("continuation") is not True:
        raise DispatchRejected("production and continuation authorization absent")
```

该文件第 140 行从 `plan_path` 按 `plan_sha256` 读取计划，第 145 行要求 spec 的计划 SHA 相同；第 290、301–303 行把同一 SHA 传入五文件聚合器、验收记录和返回回执。不能给它一个带 true 的私有计划，却声称产物绑定的是字节不同、授权全 false 的最终 D 总计划。

### 2. D 原常规 adapter 正在使用私有子计划

`task_D_v0_46_c1103_final_isolated_acceptance/package/D/c_dispatch_adapter.py:44–47`：

```python
cview={'batches':[batch],'parent_plan':r['plan'],'approval':r['approval'],
       'authorization':{'production':plan['mode']=='PRODUCTION','continuation':plan['mode']=='PRODUCTION'}}
cp=work/'c_execution_view.json';write_new(cp,cview)
csha=binding(cp)['sha256'];records=[]
```

第 78 行实际调用 `RecordingDispatcher.dispatch(plan_path=cp, plan_sha256=csha, ...)`；第 84 行按同一 csha 解析索引验收记录。这是既有调用方式，不是本轮写入或执行。

### 3. E 新恢复分支要求每个恢复范围内批次的 manifest 绑定最终总计划

`task_E_batch6_recovery_approval_v0_1/code/external_approval_contract.py:157–171`：

```python
manifest = load_bound(request['batch_index'])
same(manifest.get('batch_id'), batch_id, 'recovery index batch')
same(manifest.get('plan_sha256'), plan_sha, 'recovery index plan; old receipt forbidden')
```

第 241 行对恢复分支调用该函数，传的是 `controller_binding['sha256']`，不只对 batch0006 调用；因此 batch0007 的原 adapter 产物也会受此检查。保留原私有子计划时该 SHA 不等于最终 D 总计划；改为传最终总计划时又会在 C 第 163–164 行因 false 授权被拒绝。

## 精确阻塞与处理边界

本轮规格同时明确：最终 D 总计划授权全 false、C/E/D 产物统一最终总计划 SHA、不使用不同子计划 SHA、复用原常规转换路径、不修改 C 的授权语义。现有常规 C 入口没有与这些条件兼容的外部批准接线。

需要父会话协调的最小责任域：C 常规 `RecordingDispatcher.dispatch` 在固定 recovery 的第 0007–0020 批接受同一外部批准及最终 D 总计划，保持原普通分支限制；或者父会话明确另一个与既定“同一最终 SHA、计划不自授权”完全兼容的已有接口。此报告不自行选择方案、不修改 C/E、不把私有子计划冒充总计划，也不放松 E 的 manifest 校验。

按“字段互相冲突不得自选，停报原始缺口”要求，本轮停在这里。没有先制作一套外部调用全桩的成功流程来遮盖此实际不兼容。

## 执行事实与未完成项

- 本轮只有本机读取、SHA 核验及新增此目录的证据文档。
- 无 SSH、部署、服务/RPC、账本访问、HELD 关闭、转换、H5、原生门控或新委派。
- 原 C/E/D 文件、v0.1 阻塞证据、原候选与批准文件均未改。
- 恢复 glue 代码、diff、更新可执行计划、pending 模板、启动命令及 A–G/原常规回归：`NOT_RUN_DEPENDENCY_BLOCKED`，没有声称完成。
- 不存在本轮启动结果不确定或权限工具拒绝；状态是已核实的代码契约冲突。

完整源码哈希、行号和输入清单验证结果在 `EVIDENCE.json`；交付状态在 `HANDOFF.json`。不提供生产放行判断。
