# C runtime / source binding：提交根评审的最小方案（未实施）

## 已确定与不再追索的历史缺口

D v0.36 证明首 recording 的提交后变化可重复：已结束真实微批 rec0 少 8192 B
且整树 SHA 不同，rec1 allocated/SHA 均不变；生产 batch2–5 首 recording 同样
少 8192 B 且 SHA 不同。结合 batch6，不再按单个异常处理。不能把普通 CLI
成功延伸成退出后整树不可变的证明。

D 已读取同一部署 Python 3.9 tempfile 源码，确认模块级 tempdir 缓存。C 在
recording/.runtime 设置目录后才直接导入 SDK，同进程运行多个 recording，
仅恢复 os.environ；这是确定的生命周期边界缺口。具体依赖调用者、具体临时
文件及清理回调仍待那一次有界 observer 取证，不能由 first-only 模式直接推定。

旧 commit 仅保存总 allocated、整体 SHA、场景逐项 SHA；没有辅助 per-file
历史清单。旧缺失相对路径/字节/mtime 在现有记录中不可恢复，后来的微批观察
只能证明同路径的运行机制，不能补造旧基线。停止扩大历史扫描。

## 推荐后续常规路径：runtime 独立计费，发布树真正不可变

保持串行，不改账本 schema/服务端，不引入第二个 HELD 例外。父 dispatcher
不加载 SDK；每 recording 一个独立子进程，在 SDK 导入前设置该 recording 专属
runtime。发布根与 runtime 根是互不包含的两个同批子目录，各有明确的新 task/token。
scenes、summary、mapping、production manifest 只进入发布根；TMP/cache/mpl/numba
只进入 runtime 根。不得把 runtime 文件排除哈希后仍留在同一个 immutable 根。

建议精确生命周期：

1. 进入 recording 前照旧 _quiescent；通过后，由当前 recording 的唯一 owner
   依次申请 runtime 与发布两笔预占。两笔都经唯一 v1.2 RPC 和现读 df/项目预算。
   中间失败就停，不能已有 runtime token 时重新从派发边界重试或另发 recording。
2. worker 只写/检查两根，发布写前授权/检查点保持；runtime 明确固定上限、分段
   观察和停止，不宣称第三方 SDK 瞬时分配有绝对上界。运行中 actual 若下降，原
   monotone 闸仍拒绝并停止，不悄悄少报或永久把 runtime actual 伪装成0。
3. worker 不提交发布物；父进程记录真实 PID/start-ticks，同步等待子进程退出。
   这样后续 recording 的 SDK/cache 不能继续写本 recording 的 runtime。
4. runtime 在退出时可能缩小，不能直接把较小值送普通 commit。建议复用现有
   v1.2 残留路径：按已登记的最后 actual 把本任务 runtime token 转 HELD，随后
   原 close-held 按真实退出身份、进程引用、两次稳定树观测核算 CLOSED_RESIDUAL。
   runtime 根在任务开头已真实创建并保留，不创建假空目录、不删除残留、不改旧账。
   这需要根对“将来新建 runtime token 的正常结束核算”单独明确批准；不代表当前
   新旧生产 HELD 可以关闭。任何不满足条件都停止，不自动重试或增加例外。
5. 父进程核对发布根逐文件内容/身份/键序与 worker 候选证据，确认无 runtime、
   无活跃引用，再用原 session.commit 提交发布根。该根没有退出 cleanup，actual
   不因 runtime 删除而回落。新 per-file manifest 纳入发布根整树 hash，并把其
   hash 与真实 commit 回执一起交 D 绑定。下游只读此 immutable 发布根。
6. 两笔均终结后才到下个 recording 的 _quiescent，规则仍恰好只容许旧登记 HELD。
   没有跨 recording runtime ACTIVE，也没有把新 runtime HELD加入白名单。

v1.2 的正常 close-held 本来就支持“已退出任务残留实占核算”，可避免为 mutable
runtime 修改 ordinary commit 的单调语义或升级服务。但是它成为新的自动结束
工作流，必须先由根审查授权和隔离验证，不可当成已批准的小实现偷偷加入。
运行时清理失败/根仍有引用/前后观测不稳/任一 RPC 结果不确定都保留预占并停止。

计费分域明确：发布 artifact 是发布根实际字节，runtime residue 是另一 artifact
的实际残留字节；不将两者相加后再作为发布根 commit。runtime 预占余量只能由
原残留关闭核算释放。D 的 next/completion 四闸与 stage2checks 必须包含两笔
同时在途和各自剩余上限；不能仍只按一个 recording token 检查。runtime 上限
候选须依据 D 一次 observer 的实际范围给出并写入新配置，当前不猜数。

这是一个固定串行 owner 的双根/双预占生命周期，不做一般恢复调度框架。主要
代价是每 recording 重启解释器、残留稳定核验耗时和额外明示 runtime 容量。
若根不批准 runtime 的原接口残留关闭流程，则此方案不能实现为“只改客户端且
保持账本语义”；须另行选择方案，不可用忽略 runtime 计费或减 actual 来绕过。

## 旧 batch6：与新路径分开的显式受控复用提案

若根接受历史辅助连续性不可证明这一限制，可单独审批一个有限的 legacy 内容
重新登记规则，而不是把原 whole-tree 检查改成无条件 skip 或 allocated<=。
其适用对象必须精确列出原 batch/recording/token/task/root/artifact/原 SHA/原金额，
保留全部原 COMMITTED/事件证据和原费用，不重转、不重新 reserve recording。

新证据需包含当前完整发布集合逐文件哈希、冻结 identities/名单/配置、完整场景
SHA、summary 与场景 metadata 语义一致及 summary/mapping 冻结键序、当前辅助
清单及稳定性、旧/新整树差异和“不掌握原辅助逐文件基线”的明确声明。新基线是
经过根批准的当前内容验收，不是对历史 whole-tree 连续性作证明。摘要语义一致
不能以重序列化 pickle SHA 一致代替。

任何未列出的差异 recording 仍按原严格检查拒绝；不得由代码自动扩充例外名单。
已知 rec0 的额度原数保留，不将 937721856 改为 937713664。原新旧 HELD 和
_quiescent 都保持原规则；生产仍必须先另批 close/reconcile 新 index HELD，
然后才可能 index-only。根尚未批准此提案，不生成执行批准、不改 C guard。

## 必需验收与交接边界

1. D 完成已批准的一次有界 observer（如果既有微批没有 commit 时逐项基线）：
   实际 RPC commit 返回、第二 recording 边界、dispatcher 退出三处取证。
2. 根选定/批准上述 runtime 与源验证语义之后，C 才做版本化局部实现和隔离合成
   正反例；测试发布文件变化/辅助超边界/未退出/证据缺项/额外 HELD 的拒绝。
3. D 以实际 CLI/同环境做真实微批：发布 hash/allocated 退出后稳定、runtime 独立
   核算、两笔计费不重复、未退出/额外 HELD/不足额/证据缺失拒绝；再做 batch6
   index-only 真实输入验收。D v0.34 预算四闸和 stage2checks 不降级。
4. 隔离通过后，生产 close、batch6 恢复、7–20 续跑由根分别明确评审批准。

本次仅本机只读核对及方案文件。没有新服务器访问、代码修改、测试运行、账本
修改、HELD 关闭、转换/H5/训练或源 guard 放宽。耗时尚无可靠承诺，批准等待与
完整 index-only 未测运行时间不能伪装成确定 ETA。
