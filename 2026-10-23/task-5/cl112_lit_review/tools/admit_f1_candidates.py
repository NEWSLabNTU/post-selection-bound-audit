# -*- coding: utf-8 -*-
import json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
manifest=json.loads((R/'a_reading_manifest.json').read_text(encoding='utf8'))
rows=json.loads((R/'facet_results.json').read_text(encoding='utf8'))
admit={
'F1/1/arxiv/2':'C2：用时间平滑先验只关注相关agent，须核对是否有可部署选择与下游收益。',
'F1/1/arxiv/4':'C2：按运动学约束预筛地图上下文，须读全文核对选择作用，不能因已下载待B而排除。',
'F1/1/arxiv/5':'C2/C5：ego与交互相关agent的因果联合场景建模，须核对选择及扰动检验。',
'F1/4/arxiv/8':'C2：由初步轨迹选择关键上下文并按剩余改善潜力调节，可能覆盖选择与可兑现收益。',
'F1/1/openalex/23':'C2/C4：仅用过去轨迹学player选择mask，报告预测准确性和规划安全对基线优势。',
'F1/2/openalex/2':'C1/C2/C4/C5/C6：摘要明确冻结、固定K、LOO蒸馏、验证锁定、穷举子集及recording-level区间，疑似高重叠。',
'F1/2/openalex/13':'C2/C5/C6：冻结预测器邻居上下文扰动、历史签名、recording分离统计及纠错收益失败，可能覆盖敏感性与可用性差距。',
'F1/2/openalex/21':'C2/C4/C5：top-k历史窗口选择及选择/未选择窗口删除验证，可能覆盖输入筛选与敏感性子主张。',
'F1/3/openalex/2':'C2/C4：top-five关键邻居硬选择、物理门控及缺失/损坏输入鲁棒性，直接输入选择风险。',
'F1/3/openalex/4':'C2/C4：约束引导过滤不相关邻居并用物理attention，需核对固定预算和收益对照。',
'F1/3/openalex/6':'C2/C4：out-way attention允许交互退出，可能构成学习删除/选择竞争策略。',
'F1/3/openalex/8':'C2/C4：显式去除负面行人上下文特征并有不去除对照，不能仅因不是agent槽位就降B。',
'F1/4/openalex/15':'C1/C5：反事实credit选择稀疏agent攻击联盟、冻结世界模型并分析regret，需核对最好/最坏输入扰动。'
}
for row in rows:
 for v in row['results']:
  key='/'.join([row['facet'],str(row['index']),row['source'],str(v['rank'])])
  if key not in admit:continue
  url=v['url']; match=re.search(r'arxiv[./](?:abs/)?(\d{4}\.\d+)',url,re.I)
  pid=match.group(1) if match else url.replace('https://doi.org/','')
  if any(m['id']==pid or m['title'].lower()==v['title'].lower() for m in manifest):continue
  manifest.append(dict(id=pid,title=v['title'],authors=[],year=str(v.get('year') or v.get('date','')[:4]),url=url,venue='待API venue/出版方核定',pages=None,status='A 级必读，已读摘要；未完成全文获取/审读',priority='P2',reason=admit[key],source='raw/facet_results.json '+key,abstract=v.get('abstract'),aliases=['10.5281/zenodo.23261714'] if '23266552' in pid else ['10.5281/zenodo.23255636'] if '23261308' in pid else []))
if not any(m['id']=='2606.26424' for m in manifest):
 manifest.append(dict(id='2606.26424',title='Rethinking Training & Inference for Forecasting: Linking Winner-Take-All back to GMMs',authors=['Qiyuan Wu','Katie Luo','Bharath Hariharan','Wei-Lun Chao','Mark Campbell'],year='2026',url='https://arxiv.org/abs/2606.26424',venue='ECCV2026 accepted list；与指定论文是否同一仍待核实',pages=17,status='A 级必读，全文已获取但未完成审读',priority='P1',reason='第2节Rethinking种子消歧候选，必须全文核对后才能排除；此前未列A计数，现补入。',source='raw/paper_2606.26424_info.json'))
(R/'a_reading_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
(R/'f1_admissions.json').write_text(json.dumps(admit,ensure_ascii=False,indent=2),encoding='utf8')
print('A count',len(manifest))
