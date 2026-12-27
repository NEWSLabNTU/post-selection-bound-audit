# MTR WOMD 首读：最终程序包，给主线总表

Tier 1 - 若有错，解除科学锁的文件会绑错版本；签字之前能改正 [N01]。
Action: none

写于 {{NOW}}，MTR WOMD（241）。**首读没有批。**

## 一、四份文件

|件|位置|SHA-256|
|---|---|---|
|最终交付|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\final_check_refute_1\page\DRAFT_DELIVERY_20261224.md`|`be57fd1e3b6bfc8f692a9faa89a94ba4dd1dc6a868380b2164ef561773d1def7` [C01]|
|标签源，程序本体；说明在最终交付第五节|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py`|`6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5` [C02]|
|看守说明|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\final_check_refute_1\page\WATCH_MTR_WOMD_FIRST_READ_20261224.md`|`c0babc692986592c04cf11b09da5005570b9f529a7e07039ba9407b852bbaa5b` [C03]|
|放行草稿第二版|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json`|`20f93f01f187cd98ac19bbce3fd303e0ef017bdf9f40eadab064799b0132ecae` [C04]|

## 二、程序包清单

80 个文件，清单的摘要 `6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76` [C05]。清单在放行草稿的 `code` 一栏里。

## 三、真账本上的免标签预跑

两套拟合的最大差（毫米）和两份特征的最大差 [N02]：

|种子|N6 门槛|S 门槛|C|W1|W2|W4|特征|
|---|---|---|---|---|---|---|---|
|06|7.3e-12|1.5e-11|3.4e-12|1.8e-12|2.4e-12|1.7e-12|2.8e-14|
|07|4.7e-12|1.2e-11|1.1e-12|1.8e-12|1.8e-12|1.0e-12|2.8e-14|
|08|3.8e-12|0.0e+00|2.3e-12|1.9e-12|2.0e-12|8.0e-13|2.8e-14|

- 都小于容差的百分之一（1e-9 毫米、1e-12）：是，草稿里照派发写了 1e-7 毫米和 1e-10。
- 真标签没有打开，这是用预测造出来的替身目标量的。
- N6 的投影和门槛是三十帧相加、以米为单位的量，不是毫米；程序用同一个容差比。

## 四、第二套拟合的重核

`independent.py` 一个字节没有改，只引入 hashlib、math、itertools、numpy；主拟合的出手、选择、门槛和 C、W4、W1、W2 都与它比，不符就拒。都成立 [C06]。

## 五、两条匀速规则结果不同的窗

0 个；5,858 窗都相同，可替换的 3,247 窗也都相同 [C07]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\final_check_refute_1\page\DRAFT_DELIVERY_20261224.md | be57fd1e3b6bfc8f692a9faa89a94ba4dd1dc6a868380b2164ef561773d1def7
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\final_check_refute_1\page\WATCH_MTR_WOMD_FIRST_READ_20261224.md | c0babc692986592c04cf11b09da5005570b9f529a7e07039ba9407b852bbaa5b
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | 20f93f01f187cd98ac19bbce3fd303e0ef017bdf9f40eadab064799b0132ecae
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\final_check_refute_1\page\rec_manifest.txt | 1 | contains "6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\second_fit_check41.txt | 41 | contains "ALL HOLDS"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 182 | contains "same 5858 different 0"
N01 | nocode | 分级说明
N02 | nocode | 由脚本 make_page42.py 从三份 PRELABEL 回执里取
```
