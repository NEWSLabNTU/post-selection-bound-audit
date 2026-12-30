# P06　29L 开发 06 返回列表工程补版验收计划 [C6800][C6801][C6830]
Tier 1 - 内部类型与回传帧混用会使验收失真。首拒留存，若出现其他实质差异即停报 [C6890][C6891][C1800]。
Action: none
台北 2026-12-29 12:18。沿第 07 版两技能、v4 和原单第 1 项。T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2。只执行本机独立人工树手例，未授权接站、业务日志、真实测量、部署或评分。原文证程序仅按其设计读列名原件 [C27][C1800][C6800][C6830]。

## 0　第零步和差异 [C6800][C6801][C6802][C6803]
原单两件已按同一预期核相邻通过及填时后正文。本会话补令摘录见 records/ORDER_29L_R2.txt。只在确认前次差异仅限内存身份的内层类型后，允许另存被验程序。首输出、诊断原值及独立逐字段核显示此条件成立，原 JSON 字节逐一相同，未见与补令相抵的文件 [C6905][C6906][C6890][C6891][C6817][C6818][C6831][C6832][C6833][C6834][C6892][C6893][C6894][C6895]。
上一级原候选 a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660 [C6813] 和首次输出 1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc [C6816] 均保留。新增 P06_DEPLOY_DELTA_29L_r2.sh e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a [C6836] 只替代候选，单行差异与原因见 records/DIFF_29L_R2.txt 7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75 [C6835]。读回程序沿上级 read_delta29l.py f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f [C6814]。原计划 4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e [C6820] 及回执 ce1b8097841e6e780ecc46d10225e875569be094f1bda0560cae2508a5fb4a0d [C6821] 继续约束全部预期。原入口 accept_next29l.py 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05 [C6815] 完整保留。新版以本目录 accept_list_r2.py SHA-256 ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837] 作为独立核对入口，先核本版文证和摘要，再一次执行，写 records/accept_list_r2.txt [C6896][C6897][C6898][C6899][C6900][C6907][C6908]。

## 1　原四条完整承接与单项增量 [C6820][C6890]
R1　本目录 accept_list_r2.py SHA-256 ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837]。保留原第 11 行全部预期。手造全树的 19 件只读一次，单缺一件或控制根即拒。旧登记和部署表核对收首证，不重做 [C6901][C6899][C6816]。
R2　本目录 accept_list_r2.py SHA-256 ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837]。保留原第 12 行全部预期。正常根身份和完整文件给观察帧，单改身份、别名或字节按原例拒，内部查重仍使用元组 [C6902][C6897][C6899]。
R3　本目录 accept_list_r2.py SHA-256 ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837]。保留原第 13 行全部预期。旧外件同版仅记连续性，单改包外一件的首字节须在读回拒，创建身份未给保留待核 [C6903][C6899][C6814]。
R4　本目录 accept_list_r2.py SHA-256 ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837]。保留原第 14 行全部预期。完整原域帧只到静态观察，单改退出、字段或末行仍拒。合计沿原 58 例和原手算对象 [C6904][C6899][C6814][C6815]。
增量　本目录 accept_list_r2.py SHA-256 ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7 [C6837]。原正例外送字节须与记录中两份完整帧逐字一致，内部返回的两项身份须为列表。原单变控制别名反例仍须拒，防止在内部转换而破坏查重。仅准第 167 行返回边界的一处替换，原包装器限制同前 [C6890][C6894][C6896][C6897][C6898][C6900][C3895]。

## 2　前提与扫描 [C1800][C6830]
第 0 节按本单、补令、首次原始输出、差异和独核，第 1 节按原计划、原测试块、原登记名、未改接收程序与新版候选。底单、两次本机摘录自修、扫描和首拒随交接，未获后续许可 [C4607][C6814][C6815][C6816][C6820][C6835][C6836][C6837]。

SUPERSEDED-OK runtime06.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C4607][C6800]。
SUPERSEDED-OK ssh_log.py 仅按第 1 项限用本版本的登记、旧观察或原接口，旧授权不延续 [C3895][C6800]。

```claims
C6800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C6801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_P09_NEXT_29L.txt | 60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9
C6802 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\step0_next29l.py | 4bc05c516f91ed0740fc74f3cb9a04d212e9346379b181f9fa18494226323d52
C6803 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29k\records\step0_next29l.txt | 79a15b5f4129de8c7fab3623e63642af712f24284f83271ccb85553458e86af2
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C6813 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\P06_DEPLOY_DELTA_29L.sh | a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660
C6814 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\read_delta29l.py | f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f
C6815 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\accept_next29l.py | 4d0e976997bab3eb16c99c00798e5cff6e5ac8697eac10761cbd9a04316edd05
C6816 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 1be56697863fd7a9a24c6c89c17ec6f07ff2b927693f1d553bc9082a69f7dabc
C6817 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\diag_frame29l.py | 10764c053e9729f5c2f98ad1b1d317eb655d31e7114367506e70a1008dd1feae
C6818 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\diag_frame29l.txt | 80a76adc5a5157a4236d366aca379c5389395f4ea7989ab75ca80095233399b3
C6820 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 4295f2d5ef77535f6d47e2b5e54f7b0ad127439a134591f9f9fd683228a7304e
C6821 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\CLAIMS_PLAN_ORIGIN_29L.txt | ce1b8097841e6e780ecc46d10225e875569be094f1bda0560cae2508a5fb4a0d
C6830 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\ORDER_29L_R2.txt | 68c1bdcffb0e1887ec14196ae6b81ab546050e5487436b2349d9d8d496359c4a
C6831 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\raw_objects.py | a72fd6218d4d0f1aedab7bc127c11dc4331401d760de2a8296bcdcb7772a5733
C6832 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | b0b72f4b75f66996e4bb10153aca54cd94c66dfbfdf1ba0ab55488e57cf271c3
C6833 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\compare_raw.py | d7dee2c9870b9edc88caf6897acb0b02e1278d6d8436ad3d1bfacb172e0a8762
C6834 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\compare_raw.txt | 8138f90e1699ff6f1e6346a36d7f425aa1f501a11422a033150b8cadfb776382
C6835 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\DIFF_29L_R2.txt | 7cd48b2c61234ce30279862a3c4e1025ef6ad2e3f60aebd1f06856ad9c130c75
C6836 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a
C6837 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | ccb719d4abf8de4faf6ce2a7727a5dc69a0e6ded9b9c37c1c084d78d8adc8da7
C6890 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\ORDER_29L_R2.txt | 2 | contains "被验程序显式返回 list"
C6891 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\records\accept_next29l.txt | 204 | contains "CASE positive.full observed (0, False, True)"
C6892 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 33 | contains "[(44, 102), (44, 103)]"
C6893 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 34 | contains "[[44, 102], [44, 103]]"
C6894 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\compare_raw.txt | 17 | contains "byte equality of the complete original frames observed True"
C6895 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\compare_raw.txt | 20 | contains "RESULT: PASS"
C6896 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 167 | contains "control_ids=[list(pair) for pair in controls]"
C6897 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\P06_DEPLOY_DELTA_29L_r2.sh | 131 | contains "value[:2] not in controls"
C6898 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | 111 | contains "one substitution strictly by byte"
C6899 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | 131 | contains "original case block C6815 L327-481"
C6900 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\accept_list_r2.py | 135 | contains "unchanged wire vs both original complete frames"
C6901 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 11 | contains "R1　accept_next29l.py"
C6902 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 12 | contains "R2　accept_next29l.py"
C6903 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 13 | contains "R3　accept_next29l.py"
C6904 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\PLAN_ORIGIN_29L.md | 14 | contains "R4　accept_next29l.py"
C6905 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 3 | contains "last observed RESULT: PASS"
C6906 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\raw_objects.txt | 4 | contains "draft sha256 after fill:"
C6907 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\DIFF_29L_R2.txt | 4 | contains "查重"
C6908 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\records\DIFF_29L_R2.txt | 5 | contains "第 327–481 行原块"
```
