# Wayformer nuPlan 7b 在 142 的软件验收

Tier 3 - 固定安装退出与原根身份，供后续分段独核。〔[C01]–[C13]〕
Action: none
Kind: supplement

**WF142_SOFTWARE_ONLY 已办结。** 台北 2026 年 12 月 22 日 13:20:49 至 13:20:51，原端 #3265 退码 0，错误输出为空。原票、发出的请求、原站输出、终收锁和终收逐件对齐。受理与退出落在已准时段。〔[C01]–[C11]〕

|核项|实收|证据|
|---|---|---|
|主机和位置|arm-a100 上 /tmp3/thsxw_wf/wf1206|[C06][C09][C11]|
|dev、inode、uid|2080、151657405、1000090|[C06][C09][C11]|
|软件|29 件、4 目录、逻辑 208174 字节，完成记录写入前分配 278528 字节|[C04][C06][C09]–[C12]|
|终收 SHA-256|c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537|[C09]–[C11]|

后续按已存在的原根和身份核验。原安装不再执行。本次没有加载模型、接触研究输入、传输数据或做前向。双端传输及前向仍各按原阶段核准，逐键及全部掩码实比是前向前提。补充计划的私有登记单列，未开放标签或新增标量长期留存。〔[C01][C04][C06][C09][C13][C14]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF142_SOFTWARE_ONLY_r2.md | 6f6c0090827ca741a4c87054dc7c5e30c0bb445664d838746560e19a92a7e6de
C02 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF142_SOFTWARE_ONLY_r2.txt | 1d6505e36c1426934ca61942dd0d033ea9a1b6306f5f50c54678d4aa1f649ded
C03 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\sw142_pc01\issue_WF142_SOFTWARE_ONLY\ticket.json | 152408e3e1cae96e436d7f57452d40f332cd1e276fc7d317c759a17a28ba1126
C04 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\sw142_pc01\issue_WF142_SOFTWARE_ONLY\request.sh | 90fd1745b2a3eea48195b175787a69395ba2cff7dc904e160dfa55a17a438907
C05 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3265_10.2.15.142\meta.json | 16ca3a3595eb32bf8c4411cdacfe1d55af49c30a4b73080be96ccd89ef57a96b
C06 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3265_10.2.15.142\stdout.txt | 19d70bbc023952d88df947e6bf4f6ec77afd6873d031bedb751ee19857c8c7c1
C07 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3265_10.2.15.142\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C08 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\sw142_pc01\issue_WF142_SOFTWARE_ONLY\accept.reserved | 00b8fc03a015e67a5a87950a2af83815996085ee144acc2d01d9beb04a815011
C09 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\sw142_pc01\issue_WF142_SOFTWARE_ONLY\accepted.json | c61598e95b26646e74994e90c25042a5dcbaa33a1fb3db9262a1e146fa9ec537
C10 | sha | T5\cl_mainline_operations_20261222\audit_receipt142_01.py | 99afb77740317fe2cfb27aded14d3cf354f34df8ff85a90bd623032ef54b779a
C11 | sha | T5\cl_mainline_operations_20261222\records\audit_receipt142_01.txt | fe7bb30ddc1fb15b9c3091dc5151b37aafe1fcca2520121a3ef0cde44c4e91cd
C12 | sha | T5\cl_mainline_operations_20261222\check_wf142_software01.py | 5da5337c1cb83ed3b6322cb069c49dfa9403f17e433a956c58942c18fe8a6cee
C13 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C14 | sha | T5\cl_mainline_operations_20261222\WF7B_SUPPLEMENT_V2_RECEIPT_20261222.md | d8140884a7ce1b05b24b80b3c4166e0d6127b6ed9a74f32b33bd7cd42f47720d
```
