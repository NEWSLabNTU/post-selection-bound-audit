# NDPNet P12 29N 本岗行政输入与调用
配合 REQUEST_NDP_29N.md。所有正文只在获准原域内传递。未发送、未签发、未分配现场编号。以下是固定程序的调用约定，不生成或签发凭据。
## 行政请求
由 241 原通道保管人核定解释器、程序包位置、来源与唯一编号后，在该包内用既有受控输入描述符作为标准输入执行一次 `python3 -I -B -X utf8 admin_only.py`。包内只需 admin_only.py、preflight_n.py、reference_n.py，另两件由入口按源码哈希核对。不接受文件参数、远端查找或任意实件内容。不给三份已认证投影就不要运行。输入为一个 JSON 对象，顶层严格为 first、landed、evidence，必须由分开的原来源取得。不能照候选软件反填原凭据。
- first 由原首读配置保管岗给出。只投影 model、scope、review_only、binding、parent30.INPUTS 的同名字段和 ledgers。binding 是主程序以实际生效配置整体核定的原绑定，不能用删列后的配置重算。ledgers 按原八位颗号字符串取 manifest、manifest_sha、payload、checkpoint、S0_F0_sha。后者仅比较既有行政绑定，不重算副视图。
- landed 由 CL1169 落地岗给出原登记 files 的三条投影，依原序留整型 seed、manifest、manifest_sha256、file、bytes、sha256。逐颗载荷同首读、清单同首读并同原登记，检查点同原 R9。落地登记不替代首读。
- evidence 由独立部署、原引用与保管登记投影提供。deployed_binding 是原部署验过的配置绑定。refs_sha 是实际引用文件的已核原摘要，refs 为由该文件投影的三颗同名五项。members 仅列 native、cache、features 及按颗号后缀分开的 manifest/颗号、stream/颗号。每个角色须由保管岗提供已登记的当前整件 sha256 和布尔 isolated_no_label，并事先核定名单路径及版本。不能将没有证据的成员默认为纯净。support_bound 表示独立同版终窗轴与锚点绑定已核，support_sha 为该已核投影在原域内用 identity(list(zip(view.axis, view.pins))) 得到的传递校验，可当场在独立行政来源侧算，无需历史上另有该格式的签收。若无独立可用轴证，只报缺，不开身份或误差表。行政预检仅收这些投影，不收正文。角色名为内存接头，绝非文件路径。
- 退出零且仅 ADMIN_MATCH_ONLY 表示给定行政投影一致。MISSING_ADMIN_FIELD 或 STOP 加类别均停，不补查原件、不换来源。只读预检不能自行鉴别签名者、实际部署与保管记录，环境资源、计次和版本控制仍由统筹及原持有人核。原历史签收不作新前置。禁止把原始 JSON 或原摘要送出域。
## 候选读入
沿 verify_n.py 的导入布局和 29M 原软件，先核包版本和授权。原域传入 `reader_n.Reader(first, landed, evidence, expected_view, open_member)`。expected_view 为原独立 F0-29 View，沿 29M 的 COLUMNS。open_member(role, digest) 只由已获准原件的保管岗提供，返回经审计的不可变二进制上下文句柄。原岗须先核整件来源、允许成员、清单身份、实际摘要与不可替换性。不得据投影内的文件名拼接路径。三份流须允许同一柄内读指定区间。调用前沿原域保证各行政投影及视图固定不变。不能凭本程序启动运行或打开来源未明文件。
计量分段时只在 read 阶段取一次 `projection = reader.read()`，到 project-and-draw 阶段用 `src = ndp_m.basis(projection, reader.view)`，再按世界取一次 `bank = src.bank(code)`，向三颗共享传递 src.cell 与 bank。若无需拆段，改用一次 `src = reader.read_basis()`。同一 reader 消费即失效。无额外数据流。只交原统计岗输入，监督、拟合、抽样和真实运行另归原岗。
## 尚未出具
首读实际生效版本及部署绑定、原引用和各件现行只读行政投影、独立终窗及锚点凭据、受控句柄与开件审计、资源及编号均未由本机合成验收证明。只有原始凭据明确后才可由统筹核发实际请求。若只缺旧签收且其余均能独立核实，按 C4038 继续。
