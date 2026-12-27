# -*- coding: utf-8 -*-
import io,os,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=os.path.join(R,'records','main')
def edit(p,rs):
    s=io.open(p,encoding='utf-8').read()
    for a,b in rs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
edit(os.path.join(M,'sec1_answers.md'),[
 ('{{pang2023streaming}}（2023）、{{chang2019argoverse}}（2019）、{{marchetti2020mantra}}（2020）、{{liu2026planchange}}（2026）','{{@pang2023streaming}}、{{@chang2019argoverse}}、{{@marchetti2020mantra}}、{{@liu2026planchange}}'),
 ('- {{riskctrl2611}}（2026）','- {{@riskctrl2611}}'),('- {{yoro2026reprogram}}（2026）','- {{@yoro2026reprogram}}'),('- {{wang2026beyondvote}}（2026）','- {{@wang2026beyondvote}}'),
 ('- {{cruz2023unprocessing}}（2023）','- {{@cruz2023unprocessing}}'),('- {{rolf2020smooth}}（2020）','- {{@rolf2020smooth}}'),('- {{dinga2020}}（2020）','- {{@dinga2020}}'),('- {{li2026cosel}}（2026）','- {{@li2026cosel}}'),
 ('- {{woodworth2017}}（2017）','- {{@woodworth2017}}'),('- {{demissie2011bias}}（2011）','- {{@demissie2011bias}}'),
 ('{{diaz2005adhoc}}（2005，检索）和 {{sasaki2008b}}（2008，近邻直接作答）；语音一侧是 {{li2010inputoutput}}（2010）','{{@diaz2005adhoc}}（检索）和 {{@sasaki2008b}}（近邻直接作答）；语音一侧是 {{@li2010inputoutput}}'),
 ('{{cwi11453}}（2005，空间映射）和 {{butterworth2008afm}}（2008，反馈控制）','{{@cwi11453}}（空间映射）和 {{@butterworth2008afm}}（反馈控制）'),
 ('同年还有 {{xiong2004updating}}（水文，输入侧重训）和 {{dardenne2004a}}（近红外光谱，信息只算部分相同）','同年还有 {{@xiong2004updating}}（水文，输入侧重训）和 {{@dardenne2004a}}（近红外光谱，信息只算部分相同）'),
 ('- “做了”包括 A、B 级，以及 C 级和没有做卡片的同类比较。','- “做了”包括 A、B 级，以及 C 级和没有做卡片的同类比较。只有 D 级主张、没有两侧数字的，算在“没有做”里。'),
 ('`who` 为 `main_recent8w`','`by` 为 `main_recent8w`')])
edit(os.path.join(M,'a_note.md'),[('{{phipps2020windpp}}、{{mayer2024optimalplace}}、{{mayer2025complexity}}、{{yang2021eto}}、{{baran2020heatindex}}、{{qiu2023direct}} 两端','{{baran2020heatindex}}、{{phipps2020windpp}}、{{yang2021eto}}、{{qiu2023direct}}、{{mayer2024optimalplace}}、{{mayer2025complexity}} 两端')])
edit(os.path.join(M,'agents.md'),[('11:00–11:55','11:06–11:55'),('第二轮有 3 个在 12:43 前后由我停掉，它们没做完的部分由第三轮补上','第二轮有 3 个在 12:43 前后由我停掉，没有交回结果，它们的范围由第三轮接着查')])
edit(os.path.join(R,'tools','build_report.py'),[
 ("            if k.startswith('#'): return str(len(by[k[1]]))","            if k.startswith('#'): return str(len(by[k[1]]))\n            if k.startswith('@'): return NM[k[1:]]"),
 ("    V=special(by,tags)\n","    V=special(by,tags); NM={c['key']:'%s（%s，%s）'%(tags[c['key']],c['id_']['author'],c['id_'].get('year','')) for l in by for c in by[l]}\n"),
 ("t.append('| %s | %s，%s | %s | %s | %s |'%(tags[c['key']],c['id_']['author'],c['id_'].get('year',''),r[1],r[2],r[3]))","t.append('| %s | %s（%s，%s） | %s | %s | %s |'%(tags[c['key']],esc(c['id_']['title']),c['id_']['author'],c['id_'].get('year',''),r[1],r[2],r[3]))")])
edit(os.path.join(R,'tools','build_log.py'),[("if n in('smoke.jsonl','main_web.jsonl'): continue","if n=='main_web.jsonl': continue"),("引文图谱一步为范围 5；网页检索没有逐条标范围","引文图谱一步为范围 5；6e 是十三篇的身份检索，recent8w 是最近八周；网页检索没有逐条标范围")])
