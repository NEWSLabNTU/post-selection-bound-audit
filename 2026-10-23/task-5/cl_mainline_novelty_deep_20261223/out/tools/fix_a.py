import io
p='records/main/cards/c1_A.txt'
s=io.open(p,encoding='utf-8').read()
a='r: Table 4（p.7-8）三个语向都给了改写、译后编辑和两者相加的 xCOMET/MetricX，数值见下方“数值补充”。'
b='r: Table 4（p.7），译文质量 xCOMET(s,t)↑/MetricX(s,t)↓。英德：原文直译 .893/2.038，改写输入 .922/1.504，译后编辑（不看源句）.863/2.941，译后编辑（看源句）.879/2.515，两者 .915/1.751。英俄：.861/2.535，.921/1.135，.868/2.815，.872/2.674，.917/1.632。英中：.786/3.445，.821/1.521，.713/5.585，.746/4.363，.818/3.335。'
assert s.count(a)==1; s=s.replace(a,b)
a='r: Fig. 7 与 Table 9，数值见下方“数值补充”。'
b='r: Table 9（p.19），IDEFICS 9B，4/8/16/32 例，模型对 kNN：CIFAR-100 72.24/74.06/75.68/77.20 对 80.28/80.96/81.24/80.82；ImageNet 73.04/74.52/75.18/76.00 对 78.58/79.46/79.52/78.90；VQAv2 51.68/54.25/56.26/57.04 对 38.01/42.01/43.12/42.25；MS-COCO（CIDEr）84.65/97.98/106.44/110.36 对 57.69/57.90/59.00/61.55。'
assert s.count(a)==1; s=s.replace(a,b)
a='（保存的 PDF 见 fulltext/mayer2025complexity/meta.json）'
b='https://real.mtak.hu/224374/1/Thecomplexityanddimensionalityofmakingdeterministicphotovoltaicpowerforecastsfromensemblenumericalweatherprediction.pdf'
assert s.count(a)==1; s=s.replace(a,b)
io.open(p,'w',encoding='utf-8',newline='\n').write(s); print('ok')
