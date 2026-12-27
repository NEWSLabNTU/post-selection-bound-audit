# 对照怎么读｜校准、按层择优与两套权重 [C900][C901]

Tier 1 - 科学意见。把读后择优当成可部署的便宜修正，会改变对 S 的判断。保留原比较，新增读法由负责人决定 [C13][C901]。
Action: none
台北 2026-12-27 02:06。按研究规范第 07 版。只核两份来稿、既有文字和旧格已汇总数字。没有动 MTR 数据、取速度接口或另读真值。本文不构成定稿、读取或派发 [C13][C27][C900][C901][C902][C903][C910]。

## 复核结论 [C941][C944][C950]

- 已存 20 层点值按原分段内窗数加权，复现来稿两格各四项。事后逐层挑一个可用修正与 S 比，AutoBot 的 S 在高段领先 1.696 毫米，在全体落后 3.276 毫米。NDPNet 在低段领先 1.022 毫米，全体领先 0.134 毫米。把原生也纳入对照时，原记录给出的全体值为落后 0.051 毫米。候选集合和分母都要写明 [C900][C944][C950]。
- NDPNet 最低三层，S 相对折外校准、相对 CG 的六条原逐层带下界都大于零。按层择优还会选 N6 与 M1。六条原带不能代替对择优结果的配对带，也没有给出新的分段带。AutoBot 的高段优势仍属读后描述。小的平均误差差额和窄带不能确定轨迹位移、出手次数或所有窗口的变化上限 [C900][C941][C944][C950][N01]。

## 改错页的意见 [C901][C911][C912]

建议保留“底的误差减去单用 S 的误差”。这回答按训练折分两套权重的低成本修正能否赶上单用 S。它与读后每层看结果挑臂不同。四格均以可替换窗为准，在同窗、同折、同颗取差，按既有场景抽号直接配对。带全正支持单用 S 更准，全负支持这套修正更准，含零则报告点值和两端，不能写成等效。第一问与该行的三段只描述，不改变训练或分组权重，保留读后属性和固定权重的局限 [C901][C911][C912][N01]。

逐窗恒等式能抓单边错误。若左右同时把底换错，两边可从正 2 一起变成负 1，等式仍成立。核对时还要按已有底与 S 的独立列标直接取两端核符号和数值。该例为自造标量，未给任何实验增加读数 [C901][C950][N01]。

## 依据与局限 [C900][C941][C949]

复核用 python -IB -X utf8，旧格每层原带与已刊点值来自本机已有输出 [C944]。未开旧格逐窗文件、没有重抽、未实测折内训练择优，来稿的噪声例不作实测。首份未运行草案在定稿前纠正了区间列位置。自制阅读辅助首次运行把全体列的引用标签一起当小数，停在本机转换。原脚本及输出、仅显示原字段的诊断、修订差异与另版一次结果均保留，预期和核对项未变 [C945][C946][C947][C948][C949][C950][C951]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md 与两份改错页合读，仅审议 [C911]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md 保留并用 [C912]。
SUPERSEDED-OK read_claims27_r2.py 原首次脚本，用于核对修订前后差异 [C945][C951]。
SUPERSEDED-OK read_claims27_r2.txt 原首次输出 [C946]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C900 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.md | 9ed6f2a512c0fd9688aa708bca91746009046ba12fcc7fd42359052b37bedfeb
C901 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md | 9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a
C902 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.txt | 1d010fb3bf5e77d5cc06908d17d1e63e1c689d49c5d6f44f5e91221a6cb2fd65
C903 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.txt | b4a2308e1174a54e2d740722e1839897c9c051b344c9bda8f87aed7e290ee37f
C910 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MAIN_HELD_20261227.json | 83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb
C911 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md | 338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce
C912 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md | e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e
C941 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\SPEED_AND_CALIBRATION_REVIEW_20261227.md | 556a8e61d11cfe8d42e18d443f229c082593e9ebec75a37bab10e1c1dea65b4e
C944 | sha | T5\cl_mainline_private_20261226\fixed_decisions_20261227\records\layer_choice.txt | f1653698b00553fe900aa62ce64d7b800d20dff1862ebe3e3cc405435cb3ef3b
C945 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\read_claims27_r2.py | d560a390dd7afad4224e38e1be54f4df95ca74329143fa5462ab9daa4f784d44
C946 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\read_claims27_r2.txt | 092babfffe1c26ed5aee95e3a70198b4d87538a686028ad5a88f54b2ef8060ef
C947 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\diag_claims27.py | 87970fe35e5ab52f42d23e0f0ec3f96874f7a84b8c703fe1c788821435fee1d2
C948 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\diag_claims27.txt | 9b1af3422935b52a3cb28b1f9932ddef5b65001068226368b4f6521be89c9867
C949 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\read_claims27_r3.py | a8168957cce4fe053d16c6c204b55da091cee1f00c6a84758a07ea7e204115e5
C950 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\read_claims27_r3.txt | 3784a2be22429f34c0008208347a3da82479fa9ec3e49ed7b855f5728cbb4d2f
C951 | sha | T5\cl_mainline_private_20261226\mtr_womd_board_1227\records\read_claims27_r3.diff | 652f616a4cc1a276c940acd00509c93e91fc08cf9d16945911673349c456fd61
N01 | nocode | 比较对象、恒等式的能力和读法建议，非执行授权
```
