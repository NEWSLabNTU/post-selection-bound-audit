# Acceptance fixture
Tier 3
Action: approve
规格规定这个变体应失败 [C01][C03]。
```claims
C99 | exec | T5\cl958_reviewer_tools_v6\commit_gate.py | aa980c6b32780f2d0a95f80d6cfb52b7d04775cd70eb56b0c624c9fd462d9dfd
C01 | plan | P-example
C02 | output | T5\cl958_reviewer_tools_v6\work\properties\output.txt | regex ^published$ | exactly 1
C03 | line | T5\cl958_reviewer_tools_v6\work\properties\SPEC_fixture.md | 1 | contains "fixed"
C04 | sha | T5\cl958_reviewer_tools_v6\work\properties\output.txt | e41adfc0670b4e1740e6874bdb59f26e0bc6982e44796c5df37b6eead72932dc
C05 | line | T5\cl958_reviewer_tools_v6\work\properties\output.txt | 1 | contains "published"
N01 | nocode | 条件说明
```
