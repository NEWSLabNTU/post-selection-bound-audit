# 签字记录 CL1146：负责人签了 AutoBot 多对象 WOMD 签字单第 2 版

Tier 3 - 判错的代价：把没有签的东西记成签了，会放行一次不能重读的标签访问；恢复途径：本件只记录签字，起跑还要另外两个条件，条件满足之前不会起跑 [N01]。
Action: none

写于 2026-12-14 00:23，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 1 签了什么

- 签的是签字单 CL1142 第 2 版，按这个摘要认 [C01]。签字内容是该单第 1 节引文的全部九行，一字不改 [C01]。
- 旧版签字单 CL1135 没有签，作废 [C02]。

## 2 负责人的原话

- 12-14 00:18 经中转会话转来：“签第 2 版” [C03]。那条引用不带上文编号，我没有据它写签字记录 [N01]。
- 我在本会话问他指的是不是这一份，他回复：“是，签” [C04]。签字以这一句为准 [N01]。

## 3 签字之后还差什么

签字单的三个起跑条件，签字不替代其中任何一个 [C01]：

1. 无标签预检 b 通过。现在没有通过：P-2 停报，裁定已出，执行方要做第三版、身份核对和读源码 [C05][C06]。
2. 我读过起跑脚本并按摘要批准。还没有：脚本要照补充 01 的新表改，我没有读 [C07]。
3. 起跑当时 241 GPU0 的空闲显存不少于起跑门 [C01]。

另外我欠一份走查表新版，在批准起跑脚本之前完成 [N01]。

## 4 给执行方的用法

放行文件生成脚本里的签字记录摘要，用本件交付时的摘要，由我在批准起跑脚本的文件里写明；在那之前不要把本件放到 241 上用 [C07]。

```claims
C01 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SIGN_SHEET_CL1142_MULTIOBJ_WOMD_LABEL_ACCESS_r2.md | c7e0992a14a834eded43c66a9cede05f24db8d72a97011de6ac5513f116f87d5
C02 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\SIGN_SHEET_CL1135_MULTIOBJ_WOMD_LABEL_ACCESS.md | 4f0cbb2dbf1c3ad6da30481116f5619113c4bd1090e3b062d412bff81437bafd
C03 | line | T5\cl1145_ruling_cl1135_p2_stop_and_owner_sign_words\USER_WORDS_20261214_0018_SIGN_V2.md | 6 | contains "签第 2 版"
C04 | line | T5\cl1146_signature_multiobj_womd_sign_sheet_r2\USER_WORDS_20261214_SIGN_V2_CONFIRMED.md | 5 | contains "是，签"
C05 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1135_PRELAUNCH_STOP_P2.md | 3ad01902c22bea02ef4c3dbe1e5175a0949ca1877fdca5f0f5e5901365f9794e
C06 | sha | T5\cl1145_ruling_cl1135_p2_stop_and_owner_sign_words\RULING_CL1145_P2_STOP_IDENTITY_CHECK_AND_R3.md | 4ddeaa4a3f4261eb1b613bb8265998e1158c346a3bde6b6ab183c3afb183f771
C07 | sha | T5\cl1142_gate_codex_review_multiobj_womd_walk_and_supp_cl1135\SUPP01_CL1135_PROPERTIES_REPLACED_AFTER_REVIEW.md | 4fb641473f769046138b72b8c292f45c6a4f11ff1ebeecaa2e81a2b23c781ac4
N01 | nocode | 统筹的记录、判断、范围说明与欠项
```