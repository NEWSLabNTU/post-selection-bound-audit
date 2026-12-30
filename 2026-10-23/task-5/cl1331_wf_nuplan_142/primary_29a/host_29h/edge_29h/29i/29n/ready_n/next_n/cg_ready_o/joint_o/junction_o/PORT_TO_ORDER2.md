# P09 29O 交给 CL812 的源端调用约定

适用于 PRIMARY_LANDING_PORT_29O 第一项。按单指定，本稿仅确认既有调用，不新增代码或验收。本稿取代 INTERFACE_ORIGIN.md 草案中子端直接调用 child_exit 的建议。源端三件原字节均未变。签核和业务入口均不在本稿。

## 先核整批，再把三份原字节交给监督

- 原域保管人独立持有 source_batch.Batch。prepare() 只返回三行组成的 tuple，每行 (seed:int, issue:str, raw:bytes)。顺序必须与同一个 cg_supervisor_o.SEEDS、plan.tickets 完全相等。控制与独立见证分别从原记录核每颗 seed、issue、前置授权和排他预记的原字节摘要、来源承诺、完整票和当前主体。先行凭据的核发不能依赖完整绑定。三份齐且核准才作完整三票。
- 保管人在原进程核 batch.accept(plan) is True。仅在此之后，监督输入 bindings = tuple(raw for seed,issue,raw in rows)。不重编码，不给三元组或 Batch，不给任何快照、受托原材料或取源能力。Plan 按原三张票的 expected_sha256 对应三份 raw。父端只进 order2.supervise(plan,seed,bindings=bindings,original_code=...,review_bytes=...,channels=...,launch=...)。真实根、前件和有效单颗实令须另核。
- 控制与独立见证分别出具 source_history，顺序为 checked、reserved、三颗 proofs、approved、bound，原 preissue 三份都在 bound 前。源端 summary 的 source、generation、pins、keys_sha256 对应实际证明中的 basis、generation、pins、keys。order2 交本颗的 proof 另含 receipt，取对应独立留证行的 event。manifest 是源端传输目录摘要。它与 receipt、占用 entry、完整证明的 digest(wire(proof))、源端 summary 的摘要各有不同作用，禁止互填。
- 只用同一套已核模块对象。source_batch 和 transfer_o 使用原 native_s0.Snapshot、cg_supervisor_o.Plan/Ticket/Root、origin_ready；child_o.holder_o 必须解析到 access2/holder_o.py，不能指向同名旧八项实现。禁止从持有多颗源的进程继承内存或其他颗描述符。

## 每颗唯一回调

1. child 仅进 order2.worker(...,receive_one=receive_one)，仅获本颗 binding_bytes、proof、当次独立认证通道及原需共同管理身份。order2 核本颗 slot、reservation.entry 与独立 observer.one_transfer(entry,digest(wire(proof)))。子进程本次唯一回调签名为 receive_one(seed,entry)。此处 entry 是当前监督占用原标识，不能以来源预记摘要、issue、PID 或调用者自填文本代替。
2. 受托回调先对原登记的 plan、本颗、当前实际进程、entry、原占用、独立批准的证明和单独端点核身，且只受理一次。控制方须将同一 one_transfer 占用与发送、接收端点相互绑定。transfer_o.target 只编码 batch、seed、issue、pid、plan_sha256、binding_sha256；其中不含 entry 和端点。不能单凭 target 或 PID 放行。缺独立关联即停在收发前。
3. 本颗具备原令，且控制与见证分别证实前序首锁、撤读、实退、两账、归档和核收后，原保管进程才可 batch.deliver(seed,pid,sender)。witness.release(address,summary,sender) 和 attestor.consume(address,receiver) 须通过独立保管通道关联同一 entry、实际进程和端点。consume 恰好消费此前的一次授权，返回独立核过的原 summary 字节。不得从收到的正文自证。双方可在已独核后同时收发，不能要求发送方先等消费完数据的回执才发帧，也不能先等待子进程退出。
4. 回调只作一次下列受托调用，省略的参数均由当次已核的持有人注入。dev_proof 是开发同流见证对象，区别于 order2 的本颗 proof 字典。

```python
snap = child_o.receive_one(
    plan, seed, binding_bytes=raw, receiver=receiver, attestor=attestor,
    original_code=original_code, review_bytes=review_bytes)
port = holder_o.bind(
    snapshot=snap, original_code=original_code, review_bytes=review_bytes,
    expected_sha256=ticket.expected_sha256, binding_bytes=raw,
    authority=authority, dev=dev, proof=dev_proof)
return port
```

5. receive_one 验完整帧与 EOF，关闭接收端并核 attestor.received(address,summary)。独立方须确认同代同键、同来源、同投影、同一占用。回调返回此 Port 给 order2.worker，后续唯一链为 custody2.worker → joint_o.worker_exit，沿同一 port.audit_source。严禁调用 child_o.child_exit，严禁另调拟合入口或再收。发毕不证明成功，任何缺件、歧义或故障都保留原号并停止后颗。

独立授权记录、持有服务、隔离设施、端点和两方真实见证仍须由原角色交付。本岗仅确认源端与调用关系，双方接合验收由 CL812 承担。未开站或原研究件。见同级 ../origin2/CONTRACT_ORIGIN.md 的实际取源职责。
