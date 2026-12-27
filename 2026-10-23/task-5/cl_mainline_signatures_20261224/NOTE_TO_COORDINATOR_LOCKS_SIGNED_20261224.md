# 给统筹：MTR WOMD 科学锁已签；NDPNet 例外已同意、科学锁三项已签。两个首读都还没有批

Tier 1 - 若有错，放行件会填错格，起跑前被程序拒掉或要重填；首读批示之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:54，主线总表（二）（Claude 对话）。负责人 12 月 24 日下午的原话见 [C01][C02]，签字与裁定记录见 [C14]。本件是说明，不是派发；给执行会话的话由你写 [N02]。

## 一　MTR WOMD

1. **放行草稿可以填的四格。** 科学锁两格填解除科学锁文件的路径和填时后摘要 [C03]；容差两格填 1e-7 和 1e-10 [C03]。
2. **还空着的四格归负责人的首读批示**：批示两格、起止时间两格。放行期我建议从批示时起算七十二小时 [C03]。
3. **起跑前请执行会话只读做一件事**：在 241 上看 Wayformer 首读留下的资格回执在不在、窗数是不是 5,858，只报这两项，不开标签。路径是最终交付第 96 行点名的那一个 [C04]。不在或不符，报负责人定 [N02]。
4. 06 先单独读；停住时的回话分工和执行方加的三处更严的限制都照收 [C03]。
5. 我的走查和证据清单在同一目录，摘要 f91a8b80…、e3d4bc69…，全长见 [C05][C06]。

## 二　NDPNet

1. **〔锁〕三格**：source 填来源启用记录的摘要，fixed_decision_sha256 填固定决定记录的摘要，inventory_review_sha256 填数值清单复核记录的摘要 [C07][C08][C09]。数值清单摘要不变 [N02]。
2. **S5 的判读**：工程上收齐；照登记口径正控没有通过。负责人已同意给这一次首读限定例外 [C02]。判读件是内部件，含判定标志，不发；它的摘要是 ec379a67…，全长见 [C10]。
3. **例外要写进首读批示。** 来源启用记录写明：首读批示里没有例外那一句，它不构成启用 [C07]。你请负责人下首读批示时，请把这一句放进去。我建议的写法：“批准 NDPNet WOMD 这一次首读的限定例外：S5 正控照登记口径未通过，按主线总表的判读与建议，一次读取并披露全部局限；原指标、阈值和一次性范围不变。” 用不用这一句由负责人定 [N02]。
4. **起跑前请科研（11）做三件事，都不碰标签** [N02]：
   - 在本机把 DenseTNT 那次受托验收点名复核的文件，与 NDPNet 读本包和 S5 代码里的同名文件逐个比摘要，不同的列出来交我读。点名的文件在这份记录的 prompt 一栏里 [C11]。reader_r2.py 我比过，相同 [N03]。
   - 用包外的小程序在 241 上把正式真值来源里“定位与排窗”那一半单独走一遍：读真实的定位文件、名册和缓存，不开任何场景文件 [C12]。
   - 从 r08 演练的受限件里数一下每颗那四栏逐窗的量各有多少行非空、多少行为空，只报个数 [C12]。
5. **固定决定第三处照披露**，不在 243 重拟校准表 [C02]。
6. 论文披露两条由我记进写作备忘：这次例外和横向锚未过；NDPNet 的 W4 小效应不作“没有”的证据 [N02]。
7. 我对 NDPNet 首读的走查和证据清单复核也在目录里，见 [C12][C13]。

## 三　没有变的

两个首读批示都没有下 [C02]。无标签的动态范围表，负责人说两个首读起跑后派发 [N02]。

```claims
C01 | sha | T5\cl_mainline_owner_20261224\OWNER_AGREE_LOCKS_AND_NDP_EXCEPTION_20261224.txt | c968b1dfc5b72c709ff814eadec8d66f1daff216eec6a9fcc2e82994c6d6ba12
C02 | line | T5\cl_mainline_owner_20261224\OWNER_AGREE_LOCKS_AND_NDP_EXCEPTION_20261224.txt | 3 | contains "同意，就按你的建议来"
C03 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 96 | contains "资格回执：没找到"
C05 | sha | T5\cl_mainline_mtr_first_read_20261224\WALK_MTR_WOMD_FIRST_READ_20261224.md | f91a8b80dd8585f845de610b6f61ff5f8cc7db6bf19f2d7bd9e6ce198e78449a
C06 | sha | T5\cl_mainline_mtr_first_read_20261224\EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | e3d4bc690da0d06a812aa8df5223d38e9bef487ba565c8eab6f34ab77c3280bd
C07 | sha | T5\cl_mainline_ndp_lock_20261224\SOURCE_NDP_T1_20261224.md | 4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c
C08 | sha | T5\cl_mainline_ndp_lock_20261224\FIXED_DECISION_NDP_T1_20261224.md | 5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393
C09 | sha | T5\cl_mainline_ndp_lock_20261224\INVENTORY_REVIEW_NDP_T1_20261224.md | 9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860
C10 | sha | T5\cl_mainline_ndp_lock_20261224\JUDGEMENT_NDP_S5_20261224.md | ec379a67f6311b4161403c40b489f9ef0417142f07be6b19131d53de55de7d6c
C11 | line | T5\cl1330_keyan10\t1\DELEGATED_T1_K6_ACCEPTANCE.json | 1 | contains "T1 受托验收决定，正式生效"
C12 | sha | T5\cl_mainline_ndp_lock_20261224\WALK_NDP_T1_FIRST_READ_20261224.md | 5888765d03a269a0623fe548cf1f478b8f7619ff2e7df470fbba4dbb346901de
C13 | sha | T5\cl_mainline_ndp_lock_20261224\EVIDENCE_NDP_T1_FIRST_READ_20261224.md | e31437fe3a93613b7f28e55b87348007ccdb63cd3ce2b0bf2b9c2e5975bfaec2
C14 | sha | T5\cl_mainline_signatures_20261224\SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md | 538f6ef60fd8dabf084c0d9297e042c804b04de715dd01427f5322a4ed4e7d5f
N01 | nocode | 分级说明
N02 | nocode | 主线总表的说明、建议与安排
N03 | nocode | 我的比对：两份 reader_r2.py 的摘要前 12 位都是 520f92d4f31b
```
