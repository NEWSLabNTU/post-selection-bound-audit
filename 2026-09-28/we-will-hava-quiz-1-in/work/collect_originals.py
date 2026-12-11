from pathlib import Path
from pypdf import PdfReader
import base64,html,shutil
root=Path('outputs'); root.mkdir(exist_ok=True)
r=PdfReader(r'C:/Users/12254/xwechat_files/wxid_p856ec0ugt7y22_1547/msg/file/2026-09/教科書.pdf')
figs={465:['fig-3-46'],472:['fig-3-50-a','fig-3-50-b','fig-3-50-c'],478:[None,'fig-3-54'],479:['fig-3-55'],482:['fig-3-56'],483:['fig-3-57'],487:[None,'fig-3-59']}
for p,names in figs.items():
 for im,name in zip(r.pages[p-1].images,names):
  if name: (root/(name+'.jpg')).write_bytes(im.data)
pages=[462,463,464,465,467,471,472,478,479,481,482,483,484,487,488]
nav={'3.5':462,'3.7':462,'3.8':463,'3.9':463,'3.11':464,'3.16':467,'3.19':471,'3.25':478,'3.26':478,'3.29':481,'3.30':481,'3.31':484,'3.33':487}
s=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>Quiz 1｜指定习题原页汇编</title><style>body{font:18px system-ui;max-width:1000px;margin:36px auto;padding:0 20px;color:#172434;background:#f5f7fa}nav{display:flex;gap:12px;flex-wrap:wrap;padding:18px;background:white;position:sticky;top:0}a{color:#145ca4}img{width:100%;background:white}section{margin:36px 0}p{line-height:1.7}@media print{nav{position:static}section{break-before:page}}</style><h1>Quiz 1：13 道指定习题原页汇编</h1><p>来源：用户提供的《教科書.pdf》，美国第八版，ISBN 9780134685717。下方保留原页及附图；跨页处保留连续内容，少量相邻非指定题未裁掉。页码为这份 3466 页 PDF 的文件页码。</p><p><strong>原文件排版问题：</strong>部分公式的分数线、上标及下标已丢失，原页图片中也如此。尤其 3.5(b)、3.7(f)、3.8(e) 不能仅凭此文件无歧义复原，请勿将连在一起的字符直接当作乘法。</p><nav>']
s += [f'<a href="#p{p}">{q}</a>' for q,p in nav.items()]
s += ['</nav>']
for p in pages:
 b=Path(f'work/problems-{p:04d}.png').read_bytes()
 s.append(f'<section id="p{p}"><h2>原 PDF 第 {p} 页</h2><img alt="原 PDF 第 {p} 页" src="data:image/png;base64,{base64.b64encode(b).decode()}"></section>')
s.append('</html>'); (root/'Quiz1_全部指定习题原页.html').write_text(''.join(s),encoding='utf-8')
print('Saved original page collection and 9 figure files.')
