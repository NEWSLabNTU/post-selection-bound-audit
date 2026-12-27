# 放行件 CL1017-20：MTR nuPlan 20261008（MIG）与 20261007（GPU1）开训 [C01]

Tier 2 - 判错的代价是用错配置或错卡开训、损失最多约 4.8 天单卡训练；恢复途径：链在开训前逐项核种子与摘要，08 要 MIG 验收 PASS，每颗至多调用启动器一次 [N01]。
Action: launch package_r1/chain_mtr.py [C02]

写于 2026-12-12 12:15，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md` 的会话（「MTR nuPlan 执行会话」）[C01]。

## 1 依据

- 负责人已预先签字：开训包经统筹把关、出放行件后，验收通过就自动开训 [C03]。
- 统筹把关记录：走查 WALK_CL1017_20 [C04] 与证据清单 EVIDENCE_CL1017_20 [C05]。
- 两颗的配置与 06 a0002 相比，只差种子绑定的字段、身份与路径，08 另差 MIG 的设备字段 [C06]。

## 2 放行的对象（放置脚本按这些逐项核）

种子 20261008，配置摘要 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc [C07]，启动器摘要 89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded [C08]。

种子 20261007，配置摘要 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4 [C09]，启动器摘要 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a [C10]。

## 3 条件，全部照现在挂着的链

- 08：MIG 验收结果为 PASS 才开训；不过就停，不改判据重跑 [C11][N01]。
- 07：WF WOMD 08 写出 150/150 的结束记录、GPU1 空出 [C12]。
- 每颗至多调用启动器一次 [C13]。
- b1 若没跑成，链等 2 小时留作修复，再往下走：同意。理由是 08 不在关键路径上，2 小时不推迟整条链的终点 [C14][N01]。

## 4 开训之后

- 首步出现后交一行状态即可，不必看护 [N01]。
- 07、08 的自动续训另行处理，不在本件 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md | 53c234cce10ed2be9aa240b7d24a27f6e81830597633defff7c0fd8b07ec058b
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C03 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1105_118_AND_PRESIGN.md | 3 | contains "这样才能无缝衔接"
C04 | sha | T5\cl1017_ndp08_243_and_118_reuse\WALK_CL1017_20_MTR0708_LAUNCH_20261212.md | b284bd7a0c2a214812eb03cd163d34d9f882ec7e1bb58ea837f9e384e62a9a83
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\EVIDENCE_CL1017_20_MTR0708_LAUNCH_20261212.md | 6670b22c401b166170277f660d1901ac8f979b332f08c59b347267bcd6e7c0e5
C06 | output | T5\cl1017_ndp08_243_and_118_reuse\CONFIG_DIFF_MTR_NUPLAN_06_07_08_20261212.txt | regex ^DIFF 06 vs 0[78]: 427 keys, (20\|22) differ$ | exactly 2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | 89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 194 | contains "if res.get('result') != 'PASS':"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 8 | contains "seed 07: C2 a finished Wayformer WOMD 08 end record (150 of 150 epochs)"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 215 | contains "return self.final('LAUNCH_ALREADY_CALLED')"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 46 | contains "B1_GRACE, FIRST_STEP = 15.0, 1800.0, 7200.0, 3600.0"
N01 | nocode | 统筹的放行条件与理由
```
