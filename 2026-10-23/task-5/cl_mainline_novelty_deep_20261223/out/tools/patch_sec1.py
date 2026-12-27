# -*- coding: utf-8 -*-
import io,os
M=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'records','main')
p=os.path.join(M,'sec1_answers.md'); s=io.open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('最需要留意的是一篇只能读到摘要的：','题目与这个问题最接近的一篇只能读到摘要，所以上面的“没找到”没有把它算进去：')
r('**找到，{{#A}} 篇。**集中在五类：天气驱动的功率预测与偏差订正、时间序列的测试时适配、视觉语言模型的提示学习与测试时适配、检索与重排、上下文学习与近邻投票。\n','**找到，{{#A}} 篇。**按领域分：\n\n{{ACAT}}\n\n轨迹与运动预测里没有 A 级；驾驶规划有一篇，是 {{a261230211}}。\n')
r('表里“数值方向”只按原文报告的平均值写，不含显著性判断。{{A_NOTE}}','表里“数值方向”只按原文报告的平均值写，不含显著性判断。{{A_NOTE}}'.replace('。{{A','。\n\n{{A'))
r('最早的一篇是 {{phipps2020windpp}}（Kaleb Phipps，2020 年 9 月）。','**最早的一篇**是 {{baran2020heatindex}}（Sándor Baran，arXiv 2020 年 1 月），固定的是热指数公式。固定的是学出来的模型的，最早是 {{phipps2020windpp}}（Kaleb Phipps，arXiv 2020 年 9 月）。')
r('语音一侧是 {{li2010inputoutput}}（2010）。','语音一侧是 {{li2010inputoutput}}（2010）。\n- 工程优化与控制一侧，最早的是 {{cwi11453}}（2005，空间映射）和 {{butterworth2008afm}}（2008，反馈控制）。')
r('**找到，{{#D}} 张卡片**（另有几张 A、B 级卡片兼有主张）。','**找到，{{#D}} 张卡片**，另有 {{DN}} 张 A、B 级卡片兼有主张。')
r('- {{hardt2016equality}}（Hardt，2016）：主张先投入更好的特征和数据，做不到时才用输出后处理。\n','- {{hardt2016equality}}（Hardt，2016）：主张先投入更好的特征和数据，做不到时才用输出后处理。\n- 没有做卡片的一篇：Aditya Tanna 等，Data Presentation Over Architecture: Resampling Strategies for Credit Risk Prediction with Tabular Foundation Models（arXiv:2605.18635，2026）。它说明自己有意不加输出校准或调阈值的基线，理由是会把上下文构成的作用和事后校准混在一起（6.1 节，行 472-477）。\n')
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
p=os.path.join(M,'sec2_note.md'); s=io.open(p,encoding='utf-8').read()
r('这里记为“是”，并在卡片里写明。如果要求拟合真值也相同，{{phipps2020windpp}}、{{mayer2024optimalplace}}、{{mayer2025complexity}} 会降到 B 级。','这里记为“是”，并在卡片里写明；要求真值也相同会影响哪几篇，见第一部分（b）。两侧只是聚合方式相同、没有共用打分器的，记为“部分”。')
r('- **c5 要有原文可指。**','- **c5 要有原文可指。**明确的研究问题，或正文里说明该用哪一端、只改输出够不够、输入改动有没有必要的结论句，都算。')
r('“固定公式”指固定的部分是一个指标公式，不是学出来的模型。','“固定公式”指固定的部分是一个计算公式，不是学出来的模型。机器人和驾驶策略里，输入侧改的常常是生成策略的初始噪声或条件表示；这里统一算输入侧，并在卡片里写明。')
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
