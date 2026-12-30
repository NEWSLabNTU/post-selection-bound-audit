# 29L　两格原接收的本机增量计划 [C5160][C5161]

Tier 1 - 混用原端或收件号会误收别格凭据。只在内存装配虚构候选，原收件程序及原凭据不改，未领新号，无实发权 [C3800][C3903][C3904][C3905]。
Action: none

## 第零步 [C3900][C3901][C3902][C3903]

派发和相邻回执实算相符，填后登记及末行通过。按第 07 版两技能和 v4。本人准分格独立，旧号已用，仅沿其本机行政证据和原收件逻辑。两格既有内存归约证据不能代替本次单格包、独立执行令或现场受理。未见与分格、同域接轴和不扩读相反的本机原证 [C27][C1800][C3800][C5114][C5160][C3725][C3726][C3791][C3792][C3903]。

## 验收计划 [C3904][C3905]

各行脚本均为本目录 verify_abwf_l.py，路径及 SHA-256 见末表 C3905。预期源自分格独立和原收件器固定协议，两个虚构号、时限和日志号仅为本机造例，不据此认定实际约定。首出 records/verify_abwf_l.txt。只调用装配函数与原接收解析，不调实际入口、壳、包装器或任何原域件 [C5160][C3895][C5414][C3904][C3905]。

- 按格取件。两份同格已签虚构手稿各应得到本格请求路径及原件摘要。仅换对方号拒 order，仅换对方路径拒 path，仅换对方请求字节拒 request，仅换摘要拒 request claim [C5160][C3725][C3904][C3905]。
- 交付文证。每格回执、填后登记、正文与绑定一致应过。仅换另一回执拒 receipt bytes，仅换另一正文拒 handoff，另造回执只改末行且配其本身实算摘要拒 receipt [C1800][C3901][C3904][C3905]。
- 原口独立。沿原口路径、固定字节和单次调用，人工两个时限依次取 3900、4800，生成各自认领和行政回执共四个不同叶名，不占旧名。仅将时限设零拒 timeout，仅给模板加空格拒 template [C5414][C3895][C3791][C3904][C3905]。
- 收件关联。虚构日志号九与本格固定行政行一致应接原号、请求与状态。只换对方订单或只换已用的 ND01 均拒 terminal。原公共双流检查和域内轴手例沿已有验收，不重做 [C5414][C5418][C5420][C5435][C5438][C3904][C3905]。

## 前提范围 [C3902][C3903][C3905]

登记源为原两格普通交接、原拟用接点、ND01 行政闭环和既有收件程序。两岗的正式提交仅在点名后各自接收，本次不读草稿、不推定成件或现场。底单与扫描随本次交接 [C3711][C3712][C3725][C3791][C3792][C5414][C5160]。

SUPERSEDED-OK ssh_log.py 此处仅核原口程序字节，不执行 [C3895][C3905]。

```claims
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3711 | sha | T5\cl1329_keyan11\aux_29l\request_ab29l.py | 194efd0c9f8c2554965f050ef23a3fa7b855c278a5b39b83064fbee99382a597
C3712 | sha | T5\cl1329_keyan11\aux_29l\request_wf29l.py | 1353dd9e7b2d0c6fdc11f3a201837e35fdb71fcaf16908b348d1085018e332ce
C3725 | sha | T5\cl1329_keyan11\aux_29l\HANDOFF_AUX_29L.md | c1292364f0785df010202dbb9020ab2b2493ced033ed74c9f234f32a01195cbd
C3726 | sha | T5\cl1329_keyan11\aux_29l\CLAIMS_HANDOFF_AUX_29L.txt | 701ddb8f9a5e09a2a745e4e4c368ecc947928c30c7cd2172d29586fc5060bde0
C3791 | sha | T5\cl1329_keyan11\aux_29l_site\records\HANDOFF_ND01.md | 1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d
C3792 | sha | T5\cl1329_keyan11\aux_29l_site\records\CLAIMS_HANDOFF_ND01.txt | 3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C3900 | sha | T5\cl1329_keyan11\aux_29l_site\zero_abwf_l.py | f4f3a80862fff7c728b09d7066d128adbc55d7d3ea905d7499041095a8af7ade
C3901 | sha | T5\cl1329_keyan11\aux_29l_site\records\zero_abwf_l.txt | 53715beabf2e9bedf1f396077fbe816dc5ddcb36016a3c4bc7e1b8f4d47f2ae6
C3902 | sha | T5\cl1329_keyan11\aux_29l_site\credentials_l.py | 72f078decbf6cf6369a880b27475b8e1ea37717369a8be5e22251daf70dba7c5
C3903 | sha | T5\cl1329_keyan11\aux_29l_site\records\credentials_l.txt | 355f4a9f08792d7f69b86e29cad4bc095c3774697168c37a7d3bb3e7851cf818
C3904 | sha | T5\cl1329_keyan11\aux_29l_site\bind_abwf_l.py | ae370bc55c267a6de277f73e2d237b0273152fd7230a96ef8b479ca6e1ed4950
C3905 | sha | T5\cl1329_keyan11\aux_29l_site\verify_abwf_l.py | 799492d77e19f7ae3ef0e6d0a55134025610d13c47194042482357007759745b
C5114 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C5160 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C5161 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C5414 | sha | T5\cl1329_keyan11\aux_29l_site\receive_nd_v2.py | e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66
C5418 | sha | T5\cl1329_keyan11\aux_29l_site\PLAN_ND_SITE.md | 6b17ef29836dfd80af5e6a75dfb1e460aaf3f8e08ab3af2535f36c22a467522f
C5420 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_site.txt | 95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3
C5435 | sha | T5\cl1329_keyan11\aux_29l_site\PLAN_ND_DELTA.md | 2e3bcfd47d2121f33cf2dd2cc8ab6714d2a51720ab56a50d526682ff3dcc7255
C5438 | sha | T5\cl1329_keyan11\aux_29l_site\records\verify_v2.txt | 3963f6d0483a2b125b7a534907dc1582dbcdc7895e430d938beaed0e10cb778f
```
