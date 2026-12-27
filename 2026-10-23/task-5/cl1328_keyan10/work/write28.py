from aggregate28 import *
import final28
links.update(FULLPK=N/'cpu/wf24/WF21_tree.zip',TAB28=L/'aggregate28.py',PF=R/'progress28.sh',END=R/'terminal28.sh',HPTEST=T/'cl1326_hp_origin/admin26.sh')
final28.body=body.replace('**原方案仅删 225 次拟合，仍不够。**','**即使删去 225 次拟合并做 NumPy 分块，预算仍不足。**').replace('第一列用原实现，第二列含','原耗时列用原实现，精简列含').replace('第三列再换入','再优化列换入').replace('窗口','窗口').replace('MTR06 验收后真空卡','MTR06 验收后确认空卡').replace('142 nuPlan 07 沿原跑，未得更新实收','142 nuPlan 07 沿原跑，最近已有记录为 12/17 20:58 第 21 轮 batch 10,092，未得更新实收').replace('K6 实退即复测。','K6 实退即复测。').replace('四件额度适配已装','四件额度适配已安装').replace('空卡、可用显存','空卡、可用显存')
def build(head,section,latest=dt,name="SUMMARY_CL1328"):
 assert not any(i in head+section+latest for i in ['@DT@','@HEAD@','@WF@'])
 deliver(name,head,section,latest)
