# CL1054 text audit plan
Source is CL1054 §2 plus owner wording for H9. Tests are text and edition-scope checks, not access or implementation validation. Actual sources are separately checked by v6.
| ID | File/line | Pass wording | Single-field violation | Source |
|---|---|---|---|---|
| H-1 | M119 | never waives a T3 or T4 access requirement | waives a T3 access requirement for other passers | A04 / review 24 |
| H-2 | M73 | withhold both item 9 and item 10 interpretations | withhold only item 10 interpretations | A04 231 / review 32 |
| H-3 | M103 | before any T3 access | after T3 access, before scoring | A04 557 / review 38 |
| H-3 | R12 | 在打开本颗噪声读取前 | 在评分前，无须先核访问 | Contract T3 / review 38 |
| H-4 | M104 | it changes no other gate | it can bypass usability | Owner sequence / review 42 |
| H-4 | R12 | 不免其余任何门 | 可以免其它门 | Contract T4 / review 42 |
| H-5 | M102 | only for pairs of events that occurred | also for events that did not occur | Review 46 |
| H-5 | R14 | 仅当比较的双方都发生时 | 也把未执行标成晚于 | Contract T2 / review 46 |
| H-6 | R11 | 另外要求事前入账的决定 | 事前后备取代产品验收 | Contract E8 / review 50 |
| H-6 | R13 | 不等第三颗 | 仍等第三颗 | Contract E8 / review 50 |
| H-7 | M103 | adaptations specified by this contract | verbatim owner registration | Review 54–57 |
| H-8 | M1 | r3 candidate | r3 frozen | Review 59–63 |
| H-8 | R1 | r3 companion candidate | r3 companion frozen | Review 59–63 |
| H-9 | M76 | Before releasing a model’s first main read | After releasing a model’s first main read | Owner 23:29 / review 147 |

Audit script SHA-256 before first run: 8248eb17b6e84e7c7a92a89bfba232012c5929d39d481a977d3fcbefac70fb8a
