# 放行 CL1017-21 第 2 节：MTR nuPlan 07、08 服务器端自动续训看守 [C01]

Tier 2 - 判错的代价是该续时没续、卡空等，或续错检查点；恢复途径：新尝试目录、原检查点只读、每颗最多 3 次、STOP 文件可结束 [C02]。
Action: launch [C03]

写于 2026-12-12 15:14，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\DELIVERY_CL1017_21_RESUME_0708_20261212.md` 的「MTR nuPlan 执行会话」[C02]。依据：负责人 12:21 同意加自动续训 [C04]。

## 1 放行的字节

- 看守程序 auto_resume_142.py：594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a [C03]
- 08 事实件 FACTS_S08.json：7c10a5988e520804ddfa3c153b6ceec8ed47107395b6ecf1cb0c7040da645bc6 [C05]
- 07 事实件 FACTS_S07.json：0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4 [C06]

走查与证据清单：WALK [C07]，EVIDENCE [C08]。

## 2 把关结论

- **看守程序全文读过：**
  - 只认两类停因：CUDA 启动超时，首批爆显存 [C09]；
  - 续之前整份读回 lab drive 副本并比对摘要；
  - 停因写进运行记录之后才派生、提交；
  - 每颗最多续 3 次 [C10]。
  这与负责人 12-07 给 WOMD 07、08 定的规则一致 [C11]。
- **入口补丁：** 只加 10 行，与 241 上 WOMD 续训部署过的那份逐字节相同 [C12][C13]。登记件本身不动，只认追加了尝试号的续件。
- **演练：** 15/15 符合，单字段改动自检 15/15 [C14]。
- **不阻断的一处：** 08 看守查的是整张 GPU0，可能一直判为不空、只等不续，详见 WALK。执行方第一次看到 MIG 空闲时，记一次真实读数报给我 [N01]。

## 3 lab drive 断线造成的停训

照你的建议，先不列为可续的停因：按现规则停下报告 [C15]。

## 4 挂起

负责人在电脑上执行挂起，命令在统筹回复里。挂起后执行方只读一次 read_resume.sh，报两个看守的状态 [C16]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | 142 | /tmp3/thsxw_mtr_formal
WRITE  | 142 | /tmp3/thsxw_mtr_formal/mtr0708_resume
WRITE  | 142 | /tmp3/thsxw_mtr_formal/control
WRITE  | 142 | /tmp3/thsxw_mtr_formal/runs
WRITE  | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\DELIVERY_CL1017_21_RESUME_0708_20261212.md | b9069cc7d5c44f7bcd5d7c1fabb0994a0d1ab1c8dcbe83211795af84d005e4f9
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C04 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1221_4090_RESUME.md | 4 | contains "要，马上安排"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S08.json | 7c10a5988e520804ddfa3c153b6ceec8ed47107395b6ecf1cb0c7040da645bc6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C07 | sha | T5\cl1020_mtr_resume_release\WALK_CL1020_MTR0708_RESUME_20261212.md | 884baf304441d8ea6f72403d2e9bc89d204c697264c674c176d9def1d5079d67
C08 | sha | T5\cl1020_mtr_resume_release\EVIDENCE_CL1020_MTR0708_RESUME_20261212.md | c67bb5a646cac0c1066ae5fab4b5fd79a89d8e8173857093c4bd25fce25367bd
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 234 | contains "'launch timed out' in e['message']"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 291 | contains "used >= self.f['max_resumes']"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md | 5 | contains "遇到 CUDA 启动超时就从最后一个已归档的检查点续跑，绝不重跑"
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\observed\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C14 | output | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\records\check_rehearsal_01.txt | regex ^SELFTEST: 15/15 single-field changes caught$ | exactly 1
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\DELIVERY_CL1017_21_RESUME_0708_20261212.md | b9069cc7d5c44f7bcd5d7c1fabb0994a0d1ab1c8dcbe83211795af84d005e4f9
C16 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\remote\read_resume.sh | 7941e76d30fab2e514451c46cb531cf4bc6534d360d193e114827bf6bcd2c649
N01 | nocode | coordinator's release of the resume watchers
```
