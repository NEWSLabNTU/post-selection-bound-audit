verify_freeze.py SHA-256 40b741b5505a4fcebfe255119fd19cc32a0ccda9b68c418225299d74b85ba948

## 运行前记录的脚本 SHA-256

```text
40b741b5505a4fcebfe255119fd19cc32a0ccda9b68c418225299d74b85ba948  verify_freeze.py
75be677eefcf8eb5a66057e41008cae2cf3c55124b6e0a286d21ffe803a3ef55  compare_a.py
cba029da9588c34c0a83a792d646888e0f1fa86919cd76c1c1652a9e636830aa  check_b.py
ceff1f6e7a54a751d36558b8d75ac3a147aa16ccd76ce9897a6027162bdb7de5  run_anchor.py
05d241f1251cdf4f3b8fadd15ccd2a6b22896bf78e1985be3e53eb9ebee933df  run_stage.sh
5294ff6ffed1efdb6466878c42527a408bf2c3957c3b54bae3d02051780d7209  control.py
```

## 正式读取之前

比较 A：相同输入的 2744 个标量相等；只改 primary.p 的副本只报该路径。核对 B：三颗干跑种子的已知正例通过，三个改动亏损命中数的反例按预期判错。最终壳的三颗干跑全部通过，CL474 范围 2744 个标量、v0.10 范围 395 个标量，差异均为零。真值门计数 {'H5Truth': 0, 'check_split': 0, 'h5_open': 0}，退出码 0。

预跑通过时的运行版本：

```text
75be677eefcf8eb5a66057e41008cae2cf3c55124b6e0a286d21ffe803a3ef55  compare_a.py
cba029da9588c34c0a83a792d646888e0f1fa86919cd76c1c1652a9e636830aa  check_b.py
ceff1f6e7a54a751d36558b8d75ac3a147aa16ccd76ce9897a6027162bdb7de5  run_anchor.py
05d241f1251cdf4f3b8fadd15ccd2a6b22896bf78e1985be3e53eb9ebee933df  run_stage.sh
5294ff6ffed1efdb6466878c42527a408bf2c3957c3b54bae3d02051780d7209  control.py
```
