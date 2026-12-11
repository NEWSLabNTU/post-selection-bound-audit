# Good
Tier 1 - if this is wrong we lose one round; recovered by rerun.
Written {{NOW}} by the reviewer.
Sending this file approves running run.sh once.
f.txt:2 says hello [C01]; its digest is 55e3de25aa035be47dd32b3488eb3fe31bf9ff84d855095205b296a766e3792e [C02]. The run prints exactly one OK line [C03].
```claims
C01 | line | T5\cl1\f.txt | 2 | contains "hello"
C02 | sha | T5\cl1\f.txt | 55e3de25aa035be47dd32b3488eb3fe31bf9ff84d855095205b296a766e3792e
C03 | output | T5\cl1\f.txt | regex ^OK | exactly 1
```
