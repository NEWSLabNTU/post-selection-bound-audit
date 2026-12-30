# P12　29A 补接同一模拟目标 [C3805][C3862]
Tier 1 - 单颗投影验收的覆盖止于单颗，原拒与原输出保留，不扩真实授权 [C3855][C3856][C3860]。
Action: none
台北 2026-12-29 00:17。科研（11）只续 P12 主线。29A 已给单颗人工校准坐标加入随种子变化的偏移，再从该坐标生成目标。每颗的残差手例能过，不能据此证明三颗在比较同一个目标。保留那项边界试验，禁止把这个构造原样用于原域。按原 28E，同一格、同窗、同世界沿原锚共享一份模拟目标 [C3835][C3862][C3856][C3859]。

现批在本岗 primary_29a 下另存 shared 子目录，按原两技能和 v4 全文、原令及第零步，交一件真实可接的纯内存共用接口。在合成轴上把原锚、三颗窗序和主视图绑定到同一模拟目标，三颗各自以各自的校准位置求残差，逐帧对回同一目标。只用内造模拟值，不另定真实生成规则，不引入外部真值、示范或文件入口。预先固定脚本、预期和验收计划，正例用不同校准且共用目标，反例只改单颗目标或键序须能拒绝。自造小例核此新性质，不重跑旧验收。原域所需的真实拟合和场另列，旧接口不能证明的直说。附原输出、前提扫描和文证。首件先交，不因续件等候，无接站或实物权 [C13][C27][C1800][C3800][C3805][C3835][C3862]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C3805 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C3835 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C3855 | sha | T5\cl1329_keyan11\primary_29a\PLAN_P12_29A.md | 0f011d99a4dd17b62f17d00df27a4a19d68444e8e3c64dc5bff2893460dc15ac
C3856 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C3859 | sha | T5\cl1329_keyan11\primary_29a\verify29.py | d61deb92628e72b0b179e8173b4812b0f0810e9f5169da7ae8b85288de698ac3
C3860 | sha | T5\cl1329_keyan11\primary_29a\records\verify29.txt | 5cabb53fbde40cbe5e60abb9bb1cd831b7d05b5e04e36d4de19f9b3c506452ec
C3862 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
```
