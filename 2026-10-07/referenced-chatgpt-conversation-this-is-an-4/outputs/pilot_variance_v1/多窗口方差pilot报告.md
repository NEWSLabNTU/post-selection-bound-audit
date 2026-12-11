# 开发集冻结旧A：多窗口方差pilot

预注册20→40个开发recordings，本轮按SD上界触发追加，结束于40个，每城市10个；同一recording全部固定窗口纳入，先平均15个旧A policy的utility再窗口平均、最后recording等权。+10mm明确为全窗口效应。没有selector/risk/front-end/backbone训练，没有封存集性能或内容访问。

|模型|全窗口mean U(mm)，描述性|recording SD(mm)|SD bootstrap95%区间(mm)|正常规划SD判定线(mm)|
|---|---:|---:|---|---:|
|SF|1.236|6.643|[4.066,8.922]|53.529|
|WF|1.292|42.194|[10.412,68.440]|53.529|

阶段决策：not certified within303-resource ceiling; exploratory unless additional preregistered resources/rules。追加规则只由SD上界决定，未用meanU挑方法；20若任一上界>53.53mm自动追加预注册20，否则停止20；40不再追加。实际结束阶段40。该判定线按303个最大确认单位、每模型90%正态power计算，不能视为风险保证。

|目标recordings|SF/WF经验模拟power|联合power|SF/WF t区间覆盖率|
|---|---|---:|---|
|20|100.0%/20.8%|20.8%|95.5%/87.9%|
|80|100.0%/64.0%|64.0%|95.2%/88.5%|
|303|100.0%/99.8%|99.8%|95.1%/93.8%|

模拟以本pilot配对recording经验分布为条件，平移真实效应到SF/WF各+10mm，非实际效应估计；10,000次，保留SF/WF相关性。小样本bootstrap不能生成未观测灾难episode，不能据此否定旧重尾、保证总体尾部或保证重训A的方差。SD区间是各阶段的名义bootstrap规划区间，不保证20→40可选停止下的同时/序贯覆盖率；不据此作确认性推断。

## 条件截断补充口径

- SF：有截断窗口recordings=26，条件meanU=3.285mm，条件recording SD=16.660mm；不能把该口径当成全窗口规划尺度。
- WF：有截断窗口recordings=25，条件meanU=-10.556mm，条件recording SD=87.598mm；不能把该口径当成全窗口规划尺度。

## 规模规划，不自动下载

- SF：SD上界下每模型90%正态power所需n=11；若实际refit SD为其1.5／2倍，分别n=21／36。尺度敏感性只用于规划，不改变任何方法。
- WF：SD上界下每模型90%正态power所需n=495；若实际refit SD为其1.5／2倍，分别n=1110／1971。尺度敏感性只用于规划，不改变任何方法。

旧A15policy混合平均与未来3seed全开发refit是不同评估对象；本pilot仅提供更贴近新窗口协议的方差参考。封存20的充分性不能只凭新SD低就宣布成立，最终所需n须结合SD上界、经验尾部覆盖、refit差异及资源限制重新注册。不能把描述性meanU当开发门槛，也不能选择最好的policy/seed。303也是将所有可追加单位用于确认的乐观上限，尚不保证新增城市组成、窗口容量或最终预处理成功数。

## 实现与来源审计

每模型独立进程；GPU4090跑frozen forward，CPU生成donor-derived184D。池和nativeTopK张量相同；sameK、native no-op、重复和恢复原生ordering均逐可执行窗口检查。184D输入白名单排除labels；未来GT只计算baseline和A选择的distinct swaps utility，未生成exhaustive矩阵。旧缓存检查的6个f0 A policies之184D、scores及actions逐位一致。非截断窗口U=0为预注册same-set结构性设定，没有把这些窗口的原生ADE/变长forward兼容性认证为已完成；未来正式预测指标评价仍需核验。

接入修复记录：旧risk-vendor包优先级、旧地图根目录替换为hash核验的原暂存地图、SDK对NULL prev/next token的.hex异常（nonnull regression相同）、直接场景map_name按官方SDK读取log.map_version。原注册与每版源码、技术失败记录保留；未换窗口、未改观察状态/模型/损失/阈值。

报告CI条件于固定policies；未来确认须按3seed utility均值算recording CI、另列各seed，不能视其包含训练随机性。详细plan/REGISTRATION/CODE_REPAIRS/各window审计与SUMMARY/PLANNING留存。