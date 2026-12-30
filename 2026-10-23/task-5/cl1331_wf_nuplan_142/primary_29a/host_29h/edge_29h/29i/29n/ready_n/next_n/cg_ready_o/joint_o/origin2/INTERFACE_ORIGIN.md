# origin2 与独立监督的接线草案

程序端只在原保管进程创建 Batch(original_code=..., review_bytes=..., batch=..., runtime=..., keeper=..., witness=...)。取源预记凭据与完整绑定的摘要无循环。batch.prepare() 只交依 06、07、08 排列的三个 (seed, issue, binding_bytes) 元组，限独立监督在原域验签与建立原 sup.Ticket 和 sup.Plan。调用 batch.accept(plan) 前不可交给任何子进程。Plan 的字段沿 C6470，admin/private 仍分根。

独立岗在原 joint_o.supervise 的 launch(seed) 内仅启动无父域继承的受托子进程。子进程要先等待本次 PID 对应的单向专用端点。原保管进程另行根据当次独立证据调用 batch.deliver(seed, pid, sender)，其中 sender 仅须支持 send_bytes(bytes)、close()。不可将 batch、其他颗、源端能力、共用通道或整组绑定交给子进程。独立保管和监督分别核签端点、指派 PID、对应实令、同次占用及所有前序，不能把等待前件核对置于子进程退出之后。

本颗子进程调用 origin2 接入函数 child_exit(plan,seed,*,binding_bytes,receiver,attestor,engine,original_code,review_bytes,authority,dev,proof,authorize,seal)。入参 receiver 仅支持 recv_bytes()、close()，须有完帧 EOF。attestor 只提供本颗身份、独立承诺和单次放行，不能取其他颗。程序端不创建端点，不代批，不触目标；接收一份无标签快照并只向 joint_o.worker_exit 传同一 port 及 audit_source=port.audit_source。对接时调用方独立核部署路径无影子，必须装载 access2/holder_o.py。失败停止，不发后颗。细节以同目录最终实现为准。
