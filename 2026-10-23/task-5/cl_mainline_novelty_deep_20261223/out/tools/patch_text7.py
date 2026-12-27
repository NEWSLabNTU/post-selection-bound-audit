# -*- coding: utf-8 -*-
import io,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p=os.path.join(R,'records','main','sec4_time.md'); s=io.open(p,encoding='utf-8').read()
a='都用脚本与打开的页面比对过。{{IDNOTE}}'; assert s.count(a)==1
s=s.replace(a,a+'\n- 卡片“结果”一栏里的 2699 个小数，用脚本在存档文本里逐个查找。没有原样找到的 16 个：{{xiong2004updating}} 的 9 个因字体乱码，是对着页面图像核的；其余 7 个是页码、末尾补零，或从图上读出的约数，都看过原处。脚本只能说明数字在原文里出现，行列对应由我读表时核对。')
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
