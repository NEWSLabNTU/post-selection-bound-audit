# Good
Tier 1 - if this is wrong we lose one round; recovered by rerun.
Action: approve run.sh
Written 2026-12-05 12:06 by the reviewer.
This note is for the CL471 session only. Sending this file approves running run.sh once [C04].
f.txt:2 says hello [C01]. Its digest is 55e3de25aa035be47dd32b3488eb3fe31bf9ff84d855095205b296a766e3792e [C02]. The run prints exactly one OK line [C03].
```claims
C01 | line | T5\cl1\f.txt | 2 | contains "hello"
C02 | sha | T5\cl1\f.txt | 55e3de25aa035be47dd32b3488eb3fe31bf9ff84d855095205b296a766e3792e
C03 | output | T5\cl1\f.txt | regex ^OK | exactly 1
C04 | exec | T5\cl1\run.sh | 73cb3858a687a8494ca3323053016282f3dad39d42cf62ca4e79dda2aac7d9ac
```
