总判断：NO-GO，B 把可阻塞的磁盘工作放在了受限读取之后的 CPU 父进程和首次 GPU 租约握手中，任一处不返回就足以挂住本次运行，`Quiet` 捕获异常不能满足 fail-open 要求。

### 审查发现

1. **MUST — 保存直接阻塞 fork 和 `cpu.closed`。** `parent_r2.py:147,177–180` 的 `site.staging.shared(self.triple,self.ws)`、`self.site.staging.seed(seed,pack,checks)` 都是同步调用，后者返回后才执行 `start_projected_cpu(...)`。`projection_vault.py:125–138` 在父进程中逐帧编码、写入、`f.flush();os.fsync(f.fileno())`、`os.fsync(self.fd)`，再用 `sha(f.read(size))` 逐帧读回。若第二个 seed 的 `fsync` 停住，输入已经读了，第二个子进程却还没有 fork；系统调用不抛异常，`Quiet` 就没有机会处理。即使磁盘正常，约 73 GB 的写入和等量的逻辑读回也在关键路径上，读回命中缓存不等于没有耗时。错误路径 `projection_vault.py:235–240` 还会在同一文件系统上写 marker 并 `os.fsync(f)`。在 CPU 屏障处，`controller.py:103–106` 又先 `self.staging.confirm(...)` 才 `put(self.fd,'cpu.closed',cpu)`，所以三个检查都通过也不能保证及时留下关闭记录。**最小修复：**本次经 owner 同意保留 A、撤下 B 的同步保存和宿主绑定，重新绑定制品；若保存是放行条件，就暂不读输入。单删读回、扩大 `except` 或加 Python 超时均不能修复这个问题。

2. **MUST — 首次 lease 文件已出现，不代表 lease FD 已交付；绑定正好卡在两者之间。** `hp07_fd.py:246–249` 先 `record('lease%d'%seed,...)`，返回后才 `send_fd(host,h(msg),peer.fileno())`。`origin_outer.py:241–243` 在这个回调里执行 `if name=='lease20261006':bind_projection(raw,fields)`。若 `take(...)` 的普通文件读，或 `put(BASE/(RUN+'.projection'),...)` 的文件/目录 `fsync` 停顿（`:120–126,205–220`），guest 父进程就停在 `hp07_fd.py:169` 的 `take_fd(control,h(b))`，第一个子进程也等不到授权。`O_NONBLOCK` 不是普通磁盘 I/O 的时限，32 MiB 是长度上限，不是延迟上限。**最小修复：**从 `event()` 删除绑定调用；若保留归档，在运行及退出记录均已结算后，由独立步骤使用已落盘的首次 lease 记录绑定，失败退出也能走该步骤，不让启动、握手或退出等待它。

3. **MUST — 磁盘容量门槛不是运行资源隔离，捕获一次保存错误也不能归还已消耗的资源。** `controller.py:162,170` 只检查一次 `statv.f_bavail*statv.f_frsize>=100*2**30`。`projection_vault.py:76–79` 先 `a.tobytes('C')`，再检查 `BLOCK` 并 `b''.join(...)`；块上限不是峰值分配上限。`:127–139` 还产生脏页、读回缓存及常驻的 `records`。当后续 seed 保存时，前面已 fork 的子进程仍活着。内存回收或写回可显著拖慢它们；在实际内存限制下也可能触发 OOM kill，或令后续 `controller.py:99–100` 的 `size()>sum(...)` 不再成立。不能把 73 GB 都算成不可回收的 RAM：成功 `fsync` 后有干净可回收页；但同样不能把新增峰值算成零。另一路径是保存途中遇到配额或空间不足，`Quiet` 留下部分文件，随后**必需的**账本或 `cpu.closed` 写入也失败。9899 的 1.27 TB 快照降低了空间风险，不是预留。**最小修复：**本次不在原运行预算内启用保存。若重做，必须给保存独立的内存、I/O 和容量限制，给主流程预留资源，且主流程不等保存完成或清理；仅另开线程不行，`workers.py:65` 还要求 fork 前只有一个线程。

4. **MUST — `Quiet` 的异常边界没有覆盖整个可选操作。** `controller.py:105` 的 `self.staging.confirm(self.history,sha(cpu))` 在进入 `Quiet.confirm` 的 `try` **之前**计算 `sha(cpu)`；即便 holder 已是 `held`，仍会计算。此处若发生 `MemoryError`，会走 `controller.py:176–178` 的锁定路径，不写 `cpu.closed`。`projection_vault.py:256` 的 `self._held('seed%d'%(SEEDS.index(seed)+1) ... ,exc)` 也在处理前一次异常时才构造参数，不能保证在持续内存不足时成功。`controller.py:180–181` 的 `self.staging.drop()` 若异常退出，还会跳过 `os.close(self.fd)`。`MemoryError` **属于** `Exception`，通常的编码错误也是能吸收的；问题是出错的位置及错误处理本身。`KeyboardInterrupt`、`SystemExit` 等不在捕获范围，进程被杀更不是 Python 异常。**最小局部修复：**若保留接口，对包括参数求值在内的整个可选调用做普通异常保护，把必需 FD 的关闭放在独立的 `finally`；不要为此吞掉操作员中断。这只能补异常边界，不能代替第 1–3 项的修复。

5. **MUST — a04 准入检查可接受不完整的旧证据。** `previous05.inc:10–18`（按片段首行为 1）对 `stop`、`cpu.closed`、首个 lease 只要求 `0<st.st_size<=4096` 等文件属性，只有 `.exit`、`.bound` 进入了内容检查。若 `cpu.closed` 只留下一个字节，而其余记录与快照相同，该块仍会承认 a04 的 CPU 已关闭；前后 `st_ctime_ns` 相等只能说明检查期间没观测到变化。**最小修复：**像 `:4–6` 检查 `P/PA/slot24` 一样，对固定的 a04 终态记录使用从可信快照独立取得的完整字节摘要；不要在准入时从待验文件生成期望值。

6. **MUST — 裸 PID 复用会误拒绝。** `previous05.inc:21` 的 `not any(Path('/proc',str(pid)).exists() for pid in (...))` 在 9899 可以通过，正式启动前若无关进程取得其中一个 PID 就会拒绝，哪怕 a04 进程早已退出。**最小修复：**判定原进程身份是否还活着，使用已记录的 boot ID、PID 与进程启动时间或可信的作业身份，而非要求这些数字永远空闲。

7. **SHOULD — “文件名为 `committed`”不等于 `Quiet.confirm` 成功，宿主回执也不是原子发布。** `projection_vault.py:41–47,167` 的 `persist(self.fd,'committed',manifest)` 直接以最终名字创建文件，写完后才同步、读回。若字节已完整写入但目录 `fsync` 或读回检查失败，`Quiet` 会转 `held`，没有成功 receipt；`origin_outer.py:214–220` 却只读 `committed`、`cpu.closed` 和 lease 字段，仍可能写出成功绑定。反过来，宿主 `put`（`:120–126`）也直接创建最终名，中途出错后 `bind_projection` 返回 `False`，不保证 `.projection` 不存在。**最小修复：**区分候选文件与已验证发布的文件；绑定应需要成功 seal 后才可得到的 receipt，并匹配实际 manifest 摘要。宿主记录在独立结算步骤中用临时文件完整写入、同步后原子发布；不要以 marker 缺失作为成功证明。

8. **SHOULD — builder 验的是若干字节关系，不是所有 pin 的目标关系。** `make05.py:69–71` 的 `m = {p: cur[k] ...}` 按**旧摘要**而非引用目标替换。两个旧成员原本字节相同、只有一个后来改变时，原来指向未改变成员的 Python pin 也可能被换成另一成员的新摘要；无需哈希碰撞，`:224–226` 的“旧摘要不在源码中”反而会通过。该扫描也不覆盖一般非 `.py` 引用。另一个具体顺序是 `:209–214` 先写 `spec['files'][...]['review_only']`，后改 `server_call.py`；若它在这个表内，末尾没有对整个 `spec['files']` 的复核。**最小修复：**对最终打包再解包的制品，按显式的“引用位置 → 目标成员名”验证实际摘要，包括 `review_only` 和跨内外包的 pin。这里指出的是检查盲点，不是断言本次某个已列 pin 错了。

### 对七个问题的回答

1. **不 fail-open。** 除上述阻塞、资源和异常路径外，正常保存也会改变时序。`Quiet(self.fd,sys.argv[2])` 的求值在 `controller.py:168–173` 的 `try` 内，真实 argv 的第 2 项确为 admission 摘要；两处 `shared/seed` 调用的实参在所示代码中只是已有对象引用。`workers.py:76–78` 的 `leave()` 关闭的是子进程继承的 `vfd`，不会关闭父进程的副本；`drop()` 先置 `None`，正常重复调用不会双关。子进程仍保有运行目录 `self.fd`，`leave()` 不是文件系统权限撤销。没有证据表明读回投影文件会再读原受限 member。

2. **seal 不能改掉已经构造的 `cpu` 字节，但能阻止它被写出。** `controller.py:104–106` 只序列化一次，传给 seal 的是历史和摘要，不是可变缓冲；时间戳取在 seal **前**，不是落盘时间。也不能承诺与无保存运行逐字节相同：除时间、树摘要外，额外打开的 `vfd` 可能改变 socket 编号，而 `workers.py:17–20,67,106` 把带编号的 `channel` 放入 `t.ref`。

3. **绑定的交叉核对成立，但承诺范围有限。** `sys.argv[2]` 对应 `sha(raw)`；`hp07_fd.py:246` 的 `fields[3]` 确为 AUTH 中的历史摘要；宿主比较的是实际 `cpu.closed` 原始字节的 SHA，不依赖两端 JSON 重编码一致。它没有独立确认 seal 成功或各帧可恢复。普通 `Exception` 返回 `False`，不等于不会阻塞或被中断。所示后续握手不枚举 BASE，所以没有看到新增文件**名字本身**导致拒绝。若 CPU 关闭后、首个 lease 记录前就失败，则按现协议没有宿主绑定，不能承诺这类失败也可恢复。

4. **A 没有显示出数值回归理由。** 按包中所述 `sandbox` 将 `ENV` 显式传入，则 `--clearenv` 不抵消显式设置；私有可写 `/tmp` 下指定缓存路径，不改变确定性算法开关。9896 已覆盖实际解释器上的 `weights.load`、CUDA 推理和前后 attest，不只是 import 测试。没有证据指向另一个必然发生的用户名查询，也没有证据能排除真实 checkpoint、不同形状或延迟加载分支中的查询。

5. **给出的 a04 快照与该块相容。** `cpu.closed` 的 2016 字节在上限内，exit 是 80，否定条件只豁免首个 lease、没有豁免首个 claim，列出的 PID 当时均不存在；9899 也报告同一预检通过。潜在误接受和以后误拒绝分别见第 5、6 项。

6. **可以漏过不一致 pin。** 第 8 项给出了不需要哈希碰撞的例子。self-test 证明不编辑时可复现 a04；manifest、`pins.tsv` 和 `modules` 的末尾检查有明确覆盖范围，不证明范围外的引用指向正确目标。

7. **未从所示代码确认另一个必然在读取后触发的错误。** 不能用 9896/9897 替代生产路径验证：`trio.py:94–101` 保存的是 `stage_pack(seed)`，fork 给 CPU 的却是另造的 `NS(...,inputs=(ws,a))`。9897 证明一次普通编码 `ValueError` 后小规模运行可完成，没有验证真实 pack、资源耗尽或 I/O 不返回。不要用第四次受限读取来补这个测试。

### 无法从本包判断的事项

- 缺少完整 `sandbox`、`dispatch`、guest `put`、账本及外围结算代码，不能确认所有环境传递、目录白名单、等待时限及失败后的恢复授权条件。
- 缺少真实对象类型和帧大小分布、实际内存/磁盘配额与全尺寸合成负载测量，不能给出保存的峰值内存、最长耗时或 OOM 概率。
- 缺少完整最终归档、语义 pin 清单和未缩写的 a04 证据，不能独立重验全部摘要、`review_only` 成员关系及旧进程身份。