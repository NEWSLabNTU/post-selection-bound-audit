# P12　监督接口首交 [C3374]

Tier 1 - 本机共用端源码和依赖，供两原岗接线。未作现场调用 [C3374][C3375]。
Action: none

## 1　第零步 [C3376][C3377]

本轮派单与原交接相邻回执、填时摘要、原答、纪律和两技能已对。原计量程序提供 after_wait，旧手例以人工退出码作了一项反例，未覆盖正常计量后真实晚失败。本轮只补监督。未见与派发理由相反的证据 [C3202][C3203][C3319][C3321][C3371][C3372][C3377][C3381]。

## 2　原岗固定接法 [C3390][C3394]

- 只交 [supervise_p12.py](supervise_p12.py) 和 [逐件清单](records/runtime_sup.tsv)。每格单独新进程。将本目录 supervisor 放入导入根，先导入 supervise_p12 为 s，再导入原岗程序。父端 s.supervise(cell, worker_entry) 只接固定格名 Wayformer 或 AutoBot 和本格经核工作脚本的绝对路径。受托原岗在脚本入口调用 raise SystemExit(s.worker(cell, owner))。父端用当前解释器的隔离及禁字节码选项带入标记和格名，工作脚本应自行加入固定导入根，不能依赖当前目录或环境搜索路径。工作脚本与原岗授权另给，本件无站端执行令 [C3374][C3390]。
- owner(run) 在子进程内按原独占指定读端，只调用一次 result = run(reader)。结果只由该 owner 在原进程内保管，不新增写入，不打印，异常不得吞掉。父端不传身份或读端，不取结果对象。等实退再收行政字段，缺项不补，不重试。控制端只收本格回复字典 [C3319][C3353][C3374][C3390]。
- Wayformer 用原 cl1328_wf_origin 为另一导入根。唯一原包 p12_29h.fit_h.29i.custody_i 用 importlib 导入，reader 为同实例 Origin(keeper)，惰性视图由原入口使用。原岗另持 origins_i.ROUTE、keeper、运行环境与授权。AutoBot 传 read_ab 回调，返回 data、独立原锚 view 和 rep；沿原双支持，未改变拟合与投影。共用模块按原相对结构定位 next 和 stage_r2 [C3307][C3319][C3352][C3353][C3371][C3379][C3389][C3390]。
- AutoBot 新接口按统筹本轮转达的 CL436 回报接入。原岗在独占 attempt 内给一次性 read_ab，交给 run，第三颗用 autobot_source_29i_r2.py 内存重建路径，原基础版不得混入。只有实退监督层调用 after_wait。旧父端 run_exclusive 只有 data 向外，回调只给 blocks，因此不把旧回调接入本共用入口，原岗另交其固定工作脚本。两格互不等待。这一接法取代未交草稿 PORT_SUP.md 的待确认描述，不追查旧版本 [C3352][C3353][C3379][C3382][C3385][C3387][C3389][C3390][C3397][C3398][C3399]。

## 3　程序边界和验收 [C3365][C3381][C3393][C3394]

原清单四十四行全为 Python 源码，无研究文件。新表五十一行。both 为十九件原共用、五件两格都核摘要的 Wayformer 源码和监督端。Wayformer 另取 wf_owner。AutoBot 另取 ab_io、ab_bridge、ab_pure。ab_owner_reference 六件只列原岗接线及重建依据，按原岗最后固定版本另核，不能凭此单独启动。表内有只查摘要、导入或抽取纯定义的源码，不能据未直接调用删去。另一格专属源码、旧手例、验收、文稿、差异、回执与日志均无需随运行包。保留 T5 相对树，运行库为 Python、NumPy、SciPy、psutil 与标准库；本机版本见 C3381，AutoBot 原重建另核生产版本。此表未包含未交的原岗专有依赖 [C3230][C3319][C3352][C3365][C3379][C3381][C3383][C3389][C3392][C3393][C3394]。

仅先交接口。增量合成计划、首次原输出、差异、前提与扫描随终件另交。当前不主张监督已验或已接实物 [C3374][C3390][C3395]。

```claims
C3202 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3230 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\r4\entry_h.py | d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c
C3307 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\custody_i.py | 771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6
C3319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C3321 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\wait_next.py | 48653486d0f1d9bd5b6c5293542fc7a440953d702c585aeb7dde2781c122551f
C3352 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\ab_collect_r2.py | 9cc86888907f7f932c53e1bd7b12ddb9089edbd0697d79c97c0c2ae425de2e33
C3353 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\stage_r2\autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C3365 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\records\deps_next.tsv | 4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01
C3371 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C3372 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\CLAIMS_HANDOFF_FULL_NEXT.txt | db5675fbcc081cdb9337931799f6972d14523589846cbdd680c80b64a92360a1
C3374 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C3375 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C3376 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\zero_sup.py | 3790dd777e1367daac3dbbb5aaa42b636d16a8b018be160f646503f25b8f70a6
C3377 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_sup.txt | 307347ea54f402976e66828e499ad387ffc297eb64b22f7b44096b28f3e04feb
C3379 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\HANDOFF_AB_LIVE_AND_S0_29I.md | 7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f
C3381 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\scope_sup.txt | 4739c54b1db585d7a32f6b67883e4cd6cd2b2f40f46ac6fb4c54f34941a325d0
C3382 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_source_29i_r2.py | d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065
C3383 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\rebuild_s0_29i.py | 79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3
C3385 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_parent_s0_29i.py | bdac8bcf33b0d79e572e8c4e695100b876ac469686a0f57d08f7fb911a002100
C3387 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_parent_29i.py | 35503c677dbbabbc54726e10d77cf5123ea57123d1c08bb005e67f26131a3d7f
C3389 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\parents_sup.txt | 7a8e9271f8be9ae0a00e3397b935a97dbdaca34f2e4f7b15c3a8a351c0a82fd7
C3390 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C3392 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\manifest_sup.py | d9fa2db6f257984bda79ab87dd524de6b094951aee7cb53ad544d49c59e05fbb
C3393 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\manifest_sup.txt | 90df76eb17fd9f03d13e01630ad14c4344912daffd43db2900d72081be30708d
C3394 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_sup.tsv | d6e513fd80cc0ad9fb77eceb40d0908b17ece22d3dd0531c4e8c7fd40d2c7a22
C3395 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\added_sup.diff | 79c9cfba17346bcb00810129840c9c565f9f6be15a0c8ed72608f1bb457e6ab2
C3397 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\CLAIMS_HANDOFF_AB_LIVE_AND_S0_29I.txt | 35ce2664aa455616f3ea3b370d6c16b9ae83258670fa28d0fe745c56829d0d8b
C3398 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\zero_port.py | f37c7d25da26b3f88b6d207acfbe318d331bae22cb038bbac3482dbb9c374167
C3399 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\zero_port.txt | 60454c2ecc8c4e77ab6f5af594ec9ae23a3535fa5067c551e945bad801f30dfb
```
