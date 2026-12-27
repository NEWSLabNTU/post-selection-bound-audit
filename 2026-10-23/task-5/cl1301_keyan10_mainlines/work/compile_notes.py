"""Assemble review drafts and their exact local source bindings."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
MAP={k:str(i+1) for i,k in enumerate('ABQHFPRDNMVUXYZW TJL'.replace(' ',''))}
def reg(pre,paths):
    for i,f in enumerate(paths.split(),1):direct(pre+str(i).zfill(2),D/f)
reg('X','autobot/coverage.py autobot/SCALE.tsv autobot/ARMS.tsv autobot/ENVIRONMENT.tsv autobot/GPU_SCENARIOS.tsv autobot/RECEIPT_SEARCH.tsv records/coverage.txt sources.py autobot/COST_ADDENDUM.tsv autobot/fixed.py')
reg('Y','site/CLAUSES.tsv site/clauses.py site/CAPABILITIES.tsv site/ARCHIVE_OPTIONS.tsv records/clauses.txt')
reg('Z','wf142/CHANGES.diff wf142/STATIC.tsv wf142/COVERAGE.tsv wf142/ATTEMPTS.tsv wf142/derive.py records/static.txt wf142/r2/dev/run_full_ledger02.py wf142/r2/host142/phase.py wf142/r2/host142/forward142.py wf142/r2/code/control04.py wf142/FILES.tsv')
reg('W','dense/ESTIMATE.tsv dense/EVIDENCE.tsv ndp/CHECKLIST.tsv records/reader_review.txt dense/estimate.py dense/TRAIN_SIZE.tsv ndp/READS.tsv')
reg('T','mtr/STATUS.tsv mtr/REVIEW_PLAN.tsv mtr/status.py records/mtr.txt mtr/WHEN_COMPLETE.md')
def cid(k):return 'C'+MAP[k[0]]+k[1:]
def build(arg):
    path=D/'work'/(arg+'.in')
    body=path.read_text(encoding='utf-8-sig')
    out_name,title,kind,body=body.strip().split('\n',3)
    refs=[]
    def tags(m):
        group=m[1].split()
        for k in group:
            if k not in refs: refs.append(k)
        return ''.join('['+cid(k)+']' for k in group)
    intro=('# CL1301 · '+title+' {Q00}\nTier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.\nAction: none\n'+('Kind: '+kind+'\n' if kind!='-' else '')+
        '\n科研（10） · {{NOW}} 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis {H91 H92}\n\n')
    rendered=re.sub(r'\{([A-Z]\d\d(?: [A-Z]\d\d)*)\}',tags,intro+body)
    claims=[]; loc=[]
    for k in refs:
        p=identify(k)
        claims.append(f"{cid(k)} | sha | T5\\{p.relative_to(T)} | {sha(p)}")
        loc.append((k,cid(k),str(p),sha(p)))
    note='\n\n## 原件定位\n\n行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。\n\n'
    note+=' · '.join(k+' ['+c+']' for k,c,_,_ in loc)
    if '[C2001]' in rendered:
        claims.append('C2001 | value | T5\\'+str(identify('A42').relative_to(T))+r' | 115 | Δ = ([0-9.]+) mm | 3.1852250056378315 | exact | single')
    linesout=rendered+note+'\n\n'+chr(96)*3+'claims\n'+'\n'.join(claims)+'\n'+chr(96)*3+'\n'
    p=D/out_name
    with p.open('x',encoding='utf-8',newline='\n') as out:out.write(linesout)
    write_table('work/'+arg+'.refs',[('key','claim','path','sha256')]+loc)
    print(out_name,sha(p),len(refs))
if (D/'work/more.py').is_file():
    from more import *
for arg in sys.argv[1:]:build(arg)
