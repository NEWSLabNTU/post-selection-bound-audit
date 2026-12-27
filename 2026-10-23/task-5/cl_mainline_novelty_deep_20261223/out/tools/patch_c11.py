import re
p='records/main/cards/c11_round3c.txt'
s=open(p,encoding='utf-8').read()
a='r: Table 3（行 434-500）同表列出 kNN、加近邻输入的 XGBoost 和 TabR。'
b='r: Table 3，11 个数据集的平均名次：kNN 6.0，不加近邻的 MLP-PLR 2.0，加近邻的 TabR 1.3（第 7 页，行 434-500）。'
assert s.count(a)==1
s=s.replace(a,b)
s=s.replace('i: 把近邻的特征和标签作为模型输入。','i: 把近邻的特征和标签作为模型输入（TabR）。')
open(p,'w',encoding='utf-8',newline='\n').write(s)
