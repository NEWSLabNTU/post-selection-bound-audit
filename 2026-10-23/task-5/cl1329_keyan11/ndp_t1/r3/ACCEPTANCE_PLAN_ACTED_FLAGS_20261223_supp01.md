# 验收计划补充件 01：工具摘要（第一次运行前）

科研（11），2026-12-23 01:59，台北时间（取自上一条时钟读数 01:58:52）。补 ACCEPTANCE_PLAN_ACTED_FLAGS_20261223.md（47acb221…）第四节。

|文件（T5\cl1329_keyan11\ndp_t1\r3\ 下）|SHA-256|
|---|---|
|entry30\entry30.py（入口第 3 版）|4d10f33d7ad141ca026b531ac2265bfb3e1313aef631479f17df70ed1dec15ad|
|entry30\flags31.py|4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc|
|entry30\accept30.py（照第 2 版）|dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d|
|bind_pc.py（照第 2 版）|656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834|
|training30.py（照第 2 版）|c8bd921fec4c374d0ce12a3019c1da5c66935c882c5774a6e092f784c522c166|
|env_link_pc.py（照第 2 版）|e281b54a525a8661be2e8cc873efb107e27e4ec65f0be8f3736cfc14ac0e8b04|
|acted_decomp.py|8a318682a6663c913b9db842d8a904ef3f0a8cd87ef51d2b6634ad46f462eeb8|
|check_flags31.py|a3726e199bfb70f8e19f9ebd49e53d588fbb02f7dbe36f9123f22154f1c8c91d|
|walk_t1_r6q.py|467f94ffec457aba431d226ed6af1b8c4de5edbea05e95ba56cbee79d7d3bb19|
|compare_r6q.py|7909c54ea687760797b6449cadf93382ac02bb955000a384fec06a0452526e7f|

运行顺序：check_flags31.py；walk_t1_r6q.py 正常一次、故障一次；compare_r6q.py 正常对第 2 版快版（out_r5q_good01）、故障对正常；acted_decomp.py 正常一次、错位一次。

自造走查的 25 窗都有可换对象，所以“不可换”一类只在 check_flags31.py 的手造行里核。
