# Supplement 11 local checker loader repair

Tier 1 - A missing local decorator prevented the acceptance comparisons from starting. The first output and source diff preserve the diagnosis.
Action: none

The first invocation failed while loading the candidate's `contextmanager` decorator into the local test namespace. The repair imports that standard-library decorator. The candidate files, comparisons and expected cases follow the original recorded plan [C01]. The repair runs once on the same saved remote outputs and local candidates. [C01][C02][C03][C04][C05]

The corrected checking script is `check_supp11_candidates_r2.py`, SHA-256 `8255cf1fefaad84215dfa64d8a0a1d996c5115460c0813598c61eee1d9c7564e` [C06].

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\ACCEPTANCE_PLAN_SUPP11.md | e575370497311594ec92d5891160d8f01b2f3a075dbea65d9c5589ca316b93d6
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\acceptance_first_output.txt | 121dbe77067776684f811184ef7626d7472ce0790ff49b62d28e336330f486ab
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\checker_loader_diagnosis.json | fd629c702403e19f9ba1f6c56b7233cacebdd138271e052067f56ccd4b5c21f3
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\checker_loader_r1_to_r2.diff | 0164c7772f29b9404b37acea54ed187db2eb0fa32f7b76e9258d61d6f7e782a2
C05 | nocode | This repairs the local checking tool and authorizes one rerun under discipline E
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\check_supp11_candidates_r2.py | 8255cf1fefaad84215dfa64d8a0a1d996c5115460c0813598c61eee1d9c7564e
```
