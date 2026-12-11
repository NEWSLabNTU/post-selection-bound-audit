from pathlib import Path
import json, re, hashlib, datetime, difflib

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'sources'
LOCAL = ROOT.parent / 'readonly_consumer_binding_20261026/originals/project/unitraj'
REPOS = {
 'U': ('unitraj','vita-epfl/UniTraj'),
 'B': ('beyond','beyond-accuracy/beyond-accuracy'),
 'C': ('causal','google-research/causal-agents'),
 'S': ('scenarionet','metadriverse/scenarionet'),
 'A': ('autobots','roggirg/AutoBots'),
 'T': ('tarot','vita-epfl/TAROT'),
 'W': ('waymo','waymo-research/waymo-open-dataset'),
 'P': ('beyond_project','beyond-accuracy/beyond-accuracy.github.io'),
 'R': ('perreg','vita-epfl/PerReg'),
}
SHAS = {k:json.loads((SRC/f'{v[0]}_commit.json').read_text(encoding='utf8'))['sha'] for k,v in REPOS.items()}
SHAS['H']=json.loads((SRC/'beyond_hf_metadata.json').read_text(encoding='utf8'))['sha']
local_reads = [
 'datasets/base_dataset.py','datasets/autobot_dataset.py','datasets/__init__.py',
 'configs/config.yaml','configs/method/autobot.yaml','models/autobot/autobot.py','train.py'
]
local_rows=[]
for f in local_reads:
 raw=(LOCAL/f).read_bytes();dest=SRC/'local_unitraj'/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
 local_rows.append({'file':f,'path':str(LOCAL/f),'sha256':hashlib.sha256(raw).hexdigest()})
(ROOT/'local_source_hashes.json').write_text(json.dumps(local_rows,indent=2),encoding='utf8')
a=(SRC/'unitraj/unitraj/datasets/base_dataset.py').read_text(encoding='utf8').splitlines(True)
b=(LOCAL/'datasets/base_dataset.py').read_text(encoding='utf8').splitlines(True)
(ROOT/'local_vs_upstream.diff').write_text(''.join(difflib.unified_diff(a,b,fromfile='U/'+SHAS['U'],tofile='local/base_dataset.py')),encoding='utf8')
refs=[]
def cite(m):
 key,f,start,end=m.groups();lo=int(start);hi=int(end or start)
 if key=='L':
  path=LOCAL/f;url=path.as_posix()+f':{lo}';label='本地 '+f
 elif key=='H':
  path=SRC/'beyond_hf_README.md';url=f'https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores/blob/{SHAS[key]}/{f}#L{lo}';label='H '+f
 else:
  folder,repo=REPOS[key];path=SRC/folder/f
  if key=='P':path=SRC/'beyond_project_index.html'
  url=f'https://github.com/{repo}/blob/{SHAS[key]}/{f}#L{lo}'
  if hi>lo:url+=f'-L{hi}'
  label=key+' '+f
 lines=path.read_text(encoding='utf8').splitlines()
 if not 1<=lo<=hi<=len(lines):raise ValueError(f'Invalid citation {m.group(0)}: file has {len(lines)} lines')
 refs.append({'key':key,'file':f,'start':lo,'end':hi,'url':url})
 return f'[{label} L{lo}'+(f'–{hi}' if hi>lo else '')+f']({url})'

t=(ROOT/'report_template.md').read_text(encoding='utf8')
report=re.sub(r'@([A-Z])\(([^():]+):(\d+)(?:-(\d+))?\)',cite,t)
assert not re.search(r'@[A-Z]\(',report)
(ROOT/'REPORT_CL193.md').write_text(report,encoding='utf8')
(ROOT/'citation_checks.json').write_text(json.dumps({'checked_references':len(refs),'references':refs},ensure_ascii=False,indent=2),encoding='utf8')

now=datetime.datetime.now(datetime.timezone.utc)
out=['# SOURCES_CL193：来源与访问登记','',
 '所有网络获取均使用无 cookie jar、无 Authorization header 的匿名 HTTP，或公共网页搜索工具。未使用 GitHub/Google 连接器的账户权限。抓取器阻止登录／OAuth跳转；所有保存的仓库内容仅为代码、配置、README、许可、schema与公开元数据。论文PDF是文献，不是数据集。', '',
 '下表的“read”表示成功获取并留存原文；正文实际使用的代码范围另经 `citation_checks.json` 核验。仓库树、commit和issue API仅为元数据；没有打开树中列出的数据／模型二进制。错误保留，未将404／403写成事实结论。', '',
 '## 固定提交','', '| 记号 | 仓库 | 提交 |','|---|---|---|']
for k,(_,r) in REPOS.items():out.append(f'| {k} | [{r}](https://github.com/{r}/tree/{SHAS[k]}) | `{SHAS[k]}` |')
out += [f'| H | [HF dataset card](https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores/tree/{SHAS["H"]}) | `{SHAS["H"]}` |','',
 '## 逐来源获取记录','', '| 来源／本地快照 | 访问时间 UTC / 台北 | 提交／状态 | 内容 SHA-256 |','|---|---|---|---|']
logs=[json.loads(l) for l in (ROOT/'source_access.jsonl').read_text(encoding='utf8').splitlines() if l.strip()]
for row in logs:
 url=row['url'];stamp=datetime.datetime.fromisoformat(row['access_utc']);tw=stamp.astimezone(datetime.timezone(datetime.timedelta(hours=8)))
 commit='N/A（动态网页／API）'
 mat=re.search(r'/(?:blob|raw|trees|resolve)/([a-f0-9]{40})',url)
 if mat:commit=mat.group(1)
 mat2=re.search(r'raw.githubusercontent.com/[^/]+/[^/]+/([a-f0-9]{40})/',url)
 if mat2:commit=mat2.group(1)
 if '/commits/HEAD' in url and row['status']=='read':commit=json.loads((ROOT/row['file']).read_text(encoding='utf8'))['sha']+'（HEAD响应）'
 status=row['status']
 if row.get('error'):status+=': '+row['error'].replace('|','\\|')
 out.append(f'| [{row["file"]}]({url}) | {stamp.strftime("%Y-%m-%d %H:%M:%S")}Z / {tw.strftime("%Y-%m-%d %H:%M:%S")}+08 | {commit}<br>{status} | `{row.get("sha256","—")}` |')
out += ['', '## 本地只读来源', '', '访问日期：2026-11-14 Asia/Taipei；代码逐行阅读约20:40–20:48，最后复核与快照时间 '+now.astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat()+'. 原提交不明，内容哈希如下。', '', '| 文件 | SHA-256 |','|---|---|']
for row in local_rows:out.append(f'| [{row["file"]}]({Path(row["path"]).as_posix()}) | `{row["sha256"]}` |')
for name in ['PROMPT_CL193_womd_feasibility.md','RULINGS_2026-11-14_2037_cross_dataset_womd.md']:
 raw=(ROOT/name).read_bytes();out.append(f'| [{name}]({(ROOT/name).as_posix()}) | `{hashlib.sha256(raw).hexdigest()}` |')
out += ['', '## 公开搜索与未读边界', '',
 '- Waymo 英文下载页 https://waymo.com/open/download/：2026-11-14约20:40，web工具报告跳转Google登录，未登录，未读下载内容。motion文档页的匿名拦截另见逐来源记录。',
 '- Waymo v1.3.1和leaderboard的官方搜索索引：2026-11-14 20:47，来源 https://waymo.com/intl/de/open/download/ 与 https://waymo.com/intl/fr-ca/open/download/；仅索引片段，非登录后读取。摘要在 `sources/waymo_version_search_note.md`；没有依次打开本地化下载页绕过登录。',
 '- CausalAgents、WOMD、UniTraj、Beyond Accuracy、ScenarioNet及原作者仓库首先通过web搜索定位，然后按固定提交匿名获取原文。网页搜索时间约20:39–20:47；用于正文的来源均在上表，或本节单列。搜索中出现的同名视觉分类项目 visinf/beyond-accuracy 与本任务无关，未作为证据。',
 '- 追加checkpoint线索 PerReg：搜索读到作者仓库README与CVPR论文摘要/表格片段；报告只依赖已固定提交的README。搜索返回的CVPR原始论文URL：https://openaccess.thecvf.com/content/CVPR2025/papers/Messaoud_Towards_Generalizable_Trajectory_Prediction_using_Dual-Level_Representation_Learning_and_Adaptive_CVPR_2025_paper.pdf （约20:46，未全文获取／不作为正文数据依据）。',
 '- ScenarioNet在线文档 https://scenarionet.readthedocs.io/en/latest/example.html 、https://scenarionet.readthedocs.io/en/latest/operations.html ：约20:40–20:41读取搜索摘要；正文采用上表S提交的rst／代码进行精确定位。',
 '- 2023 WOSAC技术报告 arXiv:2306.15914v1：只用于§3.1的验证分片数量举例，未扩大为其他算法调研。',
 '- Beyond Accuracy论文 https://openreview.net/pdf?id=7axaNwvSMD ：HTTP403，未读，未认证。项目页的Paper链接为soon；未声称审阅全文。',
 '- TAROT Drive：只获取公开落地HTML及文件名；没有请求download URL。是否能完整匿名下载未确认。',
 '- Hugging Face：仅README数据卡和API元数据（包含文件名／许可）；未请求任何parquet、pkl或其他数据文件。',
 '- CausalAgents桶路径只在README／issue文字中出现，未请求桶、列举对象或获取标注／扰动文件。', '',
 '## 派生文件', '',
 '`*_text.txt`／网页提取txt为已列文献的本地文本提取，不是新外部来源；`local_vs_upstream.diff`为静态文本比较；`citation_checks.json`验证报告中每个代码行范围存在。`SHA256SUMS_CL193.txt`覆盖交付和原始来源快照（不含清单自身）。']
(ROOT/'SOURCES_CL193.md').write_text('\n'.join(out)+'\n',encoding='utf8')

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(ROOT/'PROMPT_CL193_womd_feasibility.md')=='ad2bb687995d6e6f2bb5b337881ccfe478df894300a29159b06d0d42c739a14c'
for row in local_rows:assert sha(Path(row['path']))==row['sha256']
files=sorted((f for f in ROOT.rglob('*') if f.is_file() and f.name!='SHA256SUMS_CL193.txt' and '__pycache__' not in f.parts),key=lambda p:p.relative_to(ROOT).as_posix())
manifest=''.join(f'{sha(f)}  {f.relative_to(ROOT).as_posix()}\n' for f in files)
(ROOT/'SHA256SUMS_CL193.txt').write_text(manifest,encoding='utf8')
print(json.dumps({'report_sha256':sha(ROOT/'REPORT_CL193.md'),'report_bytes':(ROOT/'REPORT_CL193.md').stat().st_size,'code_references_checked':len(refs),'manifest_files':len(files)},ensure_ascii=False))
