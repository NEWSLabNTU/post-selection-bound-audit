# g06_code_assert_nocode.md
Tier 1 - if this is wrong we lose one round; recovered by rerun.
Action: approve run.sh
Written 2026-12-05 13:08 by the reviewer.
Sending this file approves running run.sh once [C04].
每个窗口的报告写在 `report.md` 里 [N01]。
```claims
C01 | line | T5\cl1\f.txt | 2 | contains "hello"
C04 | exec | T5\cl1\run.sh | 73cb3858a687a8494ca3323053016282f3dad39d42cf62ca4e79dda2aac7d9ac
N01 | nocode | names an output file the executor writes; no code behaviour asserted
```
