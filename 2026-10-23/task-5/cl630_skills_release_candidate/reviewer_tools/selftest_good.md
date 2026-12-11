# test
Written 2026-11-23 21:38 by reviewer.
The file f.txt:2 says hello [C01]. Its digest is 3d6f08d83a5086560be1d64c9cf77088524df4941d04b2e52b8f10a5c7d3792c [C02].
The run must print exactly one hello line [C03].
```claims
C01 | line | T\cl1\f.txt | 2 | contains "hello"
C02 | sha | T\cl1\f.txt | 3d6f08d83a5086560be1d64c9cf77088524df4941d04b2e52b8f10a5c7d3792c
C03 | output | T\cl1\f.txt | regex hello | exactly 1
```
