# -*- coding: utf-8 -*-
import io,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=os.path.join(R,'records','main')
def edit(p,rs):
    s=io.open(p,encoding='utf-8').read()
    for a,b in rs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
edit(os.path.join(R,'tools','build_report.py'),[("for k in ('A_NOTE','DEPTH','CSTAR','CNONE')","for k in ('A_NOTE','DEPTH','CSTAR','CNONE','IDNOTE','SLIPS')"),("for t_ in ('time','agents','idnote','slips')","for t_ in ('time','agents','idnote','slips','cites','api')")])
edit(os.path.join(M,'sec4_time.md'),[
 ('- Semantic Scholar 的公开接口多数时候返回 429，OpenAlex 和 arXiv 也间歇返回 429；有些检索式因此没有得到命中数，日志里标为空。','{{API}}'),
 ('- 拒绝访问的站点全部记在检索日志的 `refused_sites`，没有绕过。','- 拒绝访问的站点全部记在检索日志的 `refused_sites`。除上面写明的两次外，没有绕过。'),
 ('属于这种情况。各篇列出和打开的条数在日志的 `citation_steps`。','属于这种情况。没有命中数的，是接口没有给出引用数据，不等于没有人引用。列出的条数如下，每一步的调用在日志里 `type` 为 `citation_step` 的记录中。\n\n{{CITES}}')])
edit(os.path.join(M,'slips.md'),[('- **覆盖了存档。**重复取文时，覆盖了 `out\\fulltext` 里约十篇先前存下的文本：liu2025pir、liao2026lastmile、shang2026lightgtscov、wang2025chronosteer、bourgin2014interactions、casanueva2018unican、mao2021rider、fajcik2021r2d2、cui2022decodertuning、butter2026sensors。前九个用的是同一篇的来源，最后一个从 MDPI 页面换成了 PMC 页面；其中做成卡片的，行号按现在的存档重新核过。',
 '- **覆盖了存档。**重复取文时，覆盖了 `out\\fulltext` 里十篇先前存下的文件：liu2025pir、liao2026lastmile、shang2026lightgtscov、wang2025chronosteer、mao2021rider、fajcik2021r2d2、cui2022decodertuning 是同一篇重新下载；butter2026sensors 从 MDPI 页面换成了 PMC 页面；bourgin2014interactions 和 casanueva2018unican 本来就没有正文，覆盖的是取文记录。其中做成卡片的是 {{wang2025chronosteer}}、{{mao2021rider}}、{{fajcik2021r2d2}}、{{cui2022decodertuning}}，卡片里的数字在现在的存档里都查得到。')])
