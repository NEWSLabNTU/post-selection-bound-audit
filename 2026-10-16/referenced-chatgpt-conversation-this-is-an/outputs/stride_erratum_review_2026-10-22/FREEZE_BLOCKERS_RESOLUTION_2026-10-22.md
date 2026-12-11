# 冻结前审阅意见落实记录

日期：2026-10-22（Asia/Shanghai）  
结论：3项意见均接受并落实；当前仍为冻结候选，未授权服务器执行。

注：本文件记录第一轮审阅；第二轮新增的shard硬上界与pilot层覆盖见`FREEZE_BLOCKERS_RESOLUTION_REV2_2026-10-22.md`。

## 1. H5跨层回退（blocker）

已删除`GLOBAL_MAX_FALLBACK`。对任一模型、预算层`h=(split, city)`和冻结计费组件c，只要全量计费量`X_(m,h,c)>0`而同层没有有效正计费pilot，就执行`UNESTIMABLE_STOP`。

唯一例外不是“回退”：如果在查看pilot前，代码与配置审计已证明某组件与split/city无关，可以预先把该组件定义为更粗的冻结层。该证明、层定义和哈希必须在pilot前固定；pilot后不得合并层。

## 2. 分母与成本结构

已新增先于pilot的Gate F。`bytes/raw_DB_bytes`和`bytes/target_count`都不再是默认模型，而是需要代码/格式证据批准的单组件特例。

Gate F检查固定文件/容器开销、per-anchor、per-target、可变payload、shape/dtype、padding、chunk、压缩、零样本和字节归属。结果只能为：

- `SINGLE_UNIT_APPROVED`；
- `MULTICOMPONENT_REQUIRED`；
- `UNESTIMABLE_STOP`。

多组件估计按`artifact/file + anchor + target + logical_payload_bytes`等实际结构冻结。每个pilot产物的组件字节必须恰好合计到其最终发布字节，否则停止。各组件都使用同层的observed-max stress rate；该值明确不称为保守上界。

## 3. 原子发布单元

已区分三个单位：

- 写前预算预检原子：一个有冻结字节上界、仅属于一个recording的shard/file；
- 暂存单元：当前recording的专属staging目录/组；
- 提交/发布原子：一个完整recording的全部产物。

检查发生在创建、打开或写入下一shard之前。recording完成后，再用实际暂存总字节复核并进行同文件系统、no-clobber原子发布。无界追加、跨recording共享、未知下一shard上界均不得进入pilot。

## 4. 实现和测试

参考实现已：

- 删除跨层fallback；
- 要求单组件估计显式携带`SINGLE_UNIT_APPROVED`状态；
- 增加多组件同层估计与物理字节归属闭合检查；
- 增加shard写前和recording发布前门禁。

合成预算测试27项通过；步长/Cap500逻辑测试16项通过。这些测试只验证规则实现，不替代真实writer Gate F审计或pilot验收。

## 5. 剩余停止点

下一步不是运行转换，而是用户审核修订候选。获批后才生成不可变冻结副本及最终SHA256清单；随后执行Gate F只读代码/配置审计。Gate F通过也不自动授权Gate S pilot。
