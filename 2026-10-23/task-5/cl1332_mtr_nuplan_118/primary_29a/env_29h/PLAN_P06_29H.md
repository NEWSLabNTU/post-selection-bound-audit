# 29H　开发首笔 P06 环境请求与解析验收计划 [C4800][C4903]

Tier 1 - 本机工程。若混收两路或自证实测，后续可能把缺项认成就绪。独立取证、每路单独核回，按原停点处理 [C4901][C4902][C4904][C4945]。
Action: none
台北 2026-12-29 01:41。MTR nuPlan 118 原岗。输入为原行政候选、普通代码与纯虚构响应，写入 primary_29a/env_29h。沿第 07 版 research-core、research-analysis 和核对纪律 v4 全文。两技能摘要见第零步第 13、15 行。无站端访问、实测、日志、研究输入、预约、部署、启动、收费或对外发布 [C27][C1800][C4800][C4805][C4806][C4905][C4906]。

## 0　第零步与复用 [C4800][C4801][C4802][C4803][C4804][C4806]

派发、29F 交接与前序两对文证均核正文、旁证、填时后摘要和末行。本人已明确由统筹保管日志、独立核环境，由本岗量环境。原件所述待指定已由新任命解决，既有采集假设、未知状态和各笔另批要求保留，无相反原据。原通道超时沿来件记录，不查现场或旧通道。29F 的 11 个和 9 个单错只引原证。29D 的旧验收不重跑 [C4600][C4601][C4602][C4603][C4412][C4612][C4900][C4901][C4907][C4908][C4909][C4910][C4917][C4918]。

本次只补两路原回调到原 source_part、单路解析到原 receive 的衔接、分层故障与回执边界。原控制和包引用来自首笔未发模板，解释器和两父来自原预检。程序不调用日志认证程序。部署、正式请求和真实回执仍留空。初稿 request_h.py 只留差异，首次验收仅用另稿 request_h_r2.py [C4406][C4407][C3206][C3201][C3323][C4606][C4607][C4808][C4809][C4810][C4811][C4903][C4911][C4912][C4915][C4923]。

## 1　固定版本及新增性质 [C4906][C4807][C4810][C4811][C4812]

本目录 P06_ENV_29H.in.json SHA-256 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd [C4807]。request_h_r2.py SHA-256 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1 [C4810]。parse_h.py SHA-256 a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343 [C4811]。五行共用本目录 accept_h.py SHA-256 a62441473f5856ef3e30d36707f61faf17bd5708489e96fc792667e50f891e3d [C4812]。本机 python -IB -X utf8 传验收脚本、自身摘要、填时后计划摘要及相邻旁证摘要，首次运行前固定。独占写 records/accept_h.txt，各项印观察与预期，首尾核摘要。仅以手写的虚构响应构造独立预期和虚构回执，系统、程序响应、原环境与外部核验依赖均用替身。29D 的 source_part、receive 和 29F 原采集函数用原字节，原 witness 本次只作字节输入。两路正例的返回各取一次供解析组复用 [C4903][C4911][C4912][C4915][C4927][C4929][C4932][C4812]。

- H1　accept_h.py。按原首笔和 29H 第二节，预期角色与范围、七项绑定、原两路引用、四个未发空项逐一相符。只换首笔步骤一字，装入前拒 template [C4901][C4903][C4905][C4926][C4942][C4943][C4933][C4406][C3323][C3206][C4812]。
- H2　accept_h.py。原双卷回调与 29D 相接，正常两轮每轮两父及控制根共六次虚构目录响应，原接收仅 STRUCTURE_ONLY。只改一处双卷源码，拒 source_binding 且零次响应。仅缺间隔、仅缺控制根分别报 interval_absent、control_missing。仅使目录抛未知异常，报 callback_fault，无明细、无部分包，软件正例仍可单收 [C4911][C4916][C4919][C4927][C4930][C4934][C4945][C4812]。
- H3　accept_h.py。原软件回调与 29D 相接，已部署且路径齐的虚构样例查目录和 15 件共 16 次，测量替身一次，原接收仅 STRUCTURE_ONLY。分别只改部署依据为未知或未部署，报 deployment_unconfirmed 或 bundle_not_deployed，均无目录访问。仅令目录或一个成员不可核，报 bundle_missing 或 package_incomplete。仅缺配套替身拒 dependency_mode。五种变化均不调用测量，已收的虚构双卷不受影响 [C4904][C4912][C4916][C4920][C4921][C4922][C4928][C4935][C4945][C4812]。
- H4　accept_h.py。原通道凭据、响应原字节及投影分开，正例仅核本路结构。只改退出为未知拒 exit_unconfirmed。逐一只错分支、目标、来源程序、响应摘要、时刻，前三种拒 receipt_binding，后两种拒 frame_bytes、timestamp。仅缺回执、仅换模式、仅改独立投影、仅把接收路换成独立预期，分别拒 no_receipt、mode、projection、kind [C4902][C4913][C4914][C4924][C4925][C4931][C4936][C4939][C4941][C4812]。
- H5　accept_h.py。两路原格式各单收，故障只阻当次该路。单换内层种类为预期，随手例重编码仍由原接收拒 invalid。缺项仅夹带一个包拒 fault_shape。仅重复一个键、仅截断响应、仅换一字节接收源码分别拒 encoding、malformed、invalid。以同一软件正例复核正常仍仅 STRUCTURE_ONLY。格式反例的随件摘要从变更后的手写例计算，不使用被测返回 [C4903][C4915][C4916][C4930][C4932][C4937][C4938][C4940][C4944][C4945][C4812]。

SUPERSEDED-OK request_h.py 仅为验收前初稿的差异依据，唯一受验源码是 request_h_r2.py [C4808][C4809][C4810]。
SUPERSEDED-OK HANDOFF_P06_29F.md 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4803]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29F.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4804]。
SUPERSEDED-OK disks06.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4606]。
SUPERSEDED-OK runtime06.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4607]。
SUPERSEDED-OK accept_f.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4611]。
SUPERSEDED-OK P06_ADMIN_COLLECTION_PREP_29F.md 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4600]。
SUPERSEDED-OK CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4601]。
SUPERSEDED-OK HANDOFF_P06_29D.md 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4602]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29D.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4603]。
SUPERSEDED-OK DELTA_AND_INPUTS_P06_29D.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4412]。
SUPERSEDED-OK ADMIN06_29D.in.json 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4406]。
SUPERSEDED-OK receive06.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4407]。
SUPERSEDED-OK witness.py 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C3201]。
SUPERSEDED-OK PREFLIGHT_241.in.json 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C3323]。
SUPERSEDED-OK 01_s06_f3.in 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C3206]。
SUPERSEDED-OK DELTA_P06_29F.txt 沿 29H 指定的 29F 与 29D 原稿、普通程序及其依据，保留旧版，不重复验收 [C4612]。
```claims
C4800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C4801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_P06_APPOINTMENTS_29H.txt | 73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C4802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4803 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\HANDOFF_P06_29F.md | 0a813b2a1588ee386d187e2881dac161782369ee5ba844b8bc0eca807a1dcc96
C4804 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\CLAIMS_HANDOFF_P06_29F.txt | 941d6db83368a88168e88f346eb9e294596a55cea06cb43159f1516b51630620
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4611 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 6a8977fd128901509e63d552fd099ace0c441ba0a08a7516ad6c284796025d65
C4600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ADMIN_COLLECTION_PREP_29F.md | 61b5e189305284777a2b089acd07997b26b65addff2725dfb70e1f908de46e38
C4601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ADMIN_COLLECTION_PREP_29F.txt | eecc091abdb6aeb0612fbd82bae1a872ad199d61dd260ed01a23923548849ecb
C4602 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\HANDOFF_P06_29D.md | 5620de81c765cc74caf3a6b9c0c3a959c4e35e73385ee9c5e478234064b7ab75
C4603 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\CLAIMS_HANDOFF_P06_29D.txt | 55a96cc90dccd92442526eff11742531458ba50a65be46534f7e4dc21c745668
C4412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C4407 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C4612 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\DELTA_P06_29F.txt | fc3b3bb5d995ab8acd02474704601dc049c9884d2f4062ea76b7f96ae8f6744c
C4805 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\step0_h.py | b3f1a497d279bbc44ef6ddff803d47cb0f944fc99af7880be8be181c1de2c840
C4806 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 80ab7ba97e89a9732bea93ddfccb939943c721966551c21e67cbaede360bc1bb
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C4808 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h.py | 269483c3e5876633203578bb36415671d886908fb4e468706f0e64195cdd21ec
C4809 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\DRAFT_SCOPE_H.txt | 1a418f47516740d0849017aef8f13692849f7fb88a74a79c86b4d9be9b471722
C4810 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1
C4811 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | a59483fb93a49cd89baad4aea0825158c3101b0cd84cb755a8030d0f6af59343
C4812 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | a62441473f5856ef3e30d36707f61faf17bd5708489e96fc792667e50f891e3d
C4900 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 4 | contains "VPN 恢复前不发站"
C4901 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "118 原岗量 241 环境，由统筹独立核"
C4902 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 12 | contains "不得以观测值复制成预期"
C4903 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 13 | contains "把 29F 两路和 29D 实接"
C4904 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 13 | contains "缺专属包如实分层"
C4905 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 13 | contains "仅准备、不预约、不实发"
C4906 | line | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 15 | contains "先固定增量验收计划和程序"
C4907 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 18 | contains "241 环境由 118 原岗量、统筹核"
C4908 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 19 | contains "P06 四笔"
C4909 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 3 | contains "C4801 last observed RESULT: PASS"
C4910 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\records\step0_h.txt | 22 | contains "C4804 last observed RESULT: PASS"
C4911 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 66 | contains "read(dict(route['parents']),route['control'])"
C4912 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 69 | contains "read(route['bundle'])"
C4913 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 77 | contains "receipt is the source document digest"
C4914 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 86 | contains "admin.pin(packet) == reference['projection']"
C4915 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 167 | contains "def receive(admin, desk, entry, route, packets, independent"
C4916 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 177 | contains "result[key] = 'STRUCTURE_ONLY'"
C4917 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 66 | contains "single changes observed (11, 9) expected (11, 9)"
C4918 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\records\accept_f.txt | 78 | contains "RESULT: PASS"
C4919 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 134 | contains "def disks(parents, control, *, interval_s, io=None)"
C4920 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 85 | contains "bundle_missing"
C4921 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 86 | contains "package_incomplete"
C4922 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 89 | contains "report = witness.measure(bundle)"
C4923 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 39 | contains "同一步 worker_template 的解释器"
C4924 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 25 | contains "Must not originate from runtime_observed"
C4925 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 7 | contains "原件摘要与投影摘要分开"
C4926 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 3 | contains "PC_REVIEW_ONLY"
C4927 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 91 | contains "packet = receiver.source_part(request, kind, origin, read)"
C4928 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 119 | contains "if deployed is not True"
C4929 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 77 | contains "result = receive.receive(admin, desk, None, route, {kind:packet}, {kind:ref})"
C4930 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 67 | contains "packet is None and ref['projection'] is None"
C4931 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 50 | contains "exit_unconfirmed"
C4932 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 94 | contains "Hand-constructed reference"
C4933 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 192 | contains "H1 changed step"
C4934 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 223 | contains "source_binding"
C4935 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 231 | contains "deployment_unconfirmed"
C4936 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 242 | contains "receipt_binding"
C4937 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 261 | contains "H5 duplicate"
C4938 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 264 | contains "H5 retained software"
C4939 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\accept_h.py | 252 | contains "H4 no expected input"
C4940 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 59 | contains "req.canonical(packet_frame)==frame"
C4941 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\parse_h.py | 71 | contains "admin.pin(packet)==ref['projection']"
C4942 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 60 | contains "spec = review(template)"
C4943 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 55 | contains "sha(buf) == spec['bindings'][name]"
C4944 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 168 | contains "Call with any one component"
C4945 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 6 | contains "错误仅阻当前提交"
```
