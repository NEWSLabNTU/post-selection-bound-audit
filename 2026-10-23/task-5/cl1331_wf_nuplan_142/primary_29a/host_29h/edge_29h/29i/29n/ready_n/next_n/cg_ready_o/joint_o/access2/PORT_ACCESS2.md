# CG 开发回执增量

仅替换 joint_o 的 holder_o.py，在同一解释器、同一模块身份下使用。不开第二个 Port，也不重取账。取用的是进程内绑定方法 audit_source=port.audit_source。其余依赖取原 native_s0、origin_ready、projection_ready 和 reader_ready。原 PORT_JOINT_O 关于核账八项的两处说明由本条更新，监督最终行政记录仍保留原八项。

见证 proof.journal(scope) 须在原 proof.end 成功后，同一笔独立见证内交原六项 scope、activations、h5_checks、attempts、completed、closed 及顶层 generation。scope 仍只有 seed、binding_sha256 和快照摘要 generation。顶层 generation 须由见证从实际同源描述符证据中给出 dev、ino、size、mtime_ns、ctime_ns 顺序的五个整数。不能用快照摘要、调用方期望或监督预算代填。没有这些独立证据就停，不再取源或回填。

Port.audit_source 只在已关闭且已核收原账时调用一次。尝试和完成两份原序列必须同原名单逐位一致，分别计长度给 attempts 和 lookups。完成键序用 UTF-8 紧凑 JSON 数组，非 ASCII 不转义，末尾一个 LF。另将独立见证与原已核描述符逐位同型比过的 generation 交监督。监督核 11 项仅记原 8 项。域内新增三项不对外，未增加任何启用、尝试、读取、签发或持久记录。
