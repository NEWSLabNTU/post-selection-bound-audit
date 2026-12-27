from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
import traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
checks=[["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.py","c4a68f297a476e5734dd188180796d56e76b279e0f0c0a4c51f7ff63f5f8510a"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.txt","5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"]]
for path,h in checks:ck(path,sha((root/path).read_bytes()),h)
a=json.loads((root/checks[0][0]).read_bytes())
say('administrative resource keys',sorted(k for k in a if re.search('quota|cpu|core|thread|budget|resource|limit|memory|time|cap|space|poll|duration|bound',k,re.I)))
for k,v in a.items():
    if re.search('quota|cpu|core|thread|budget|resource|limit|memory|time|cap|space|poll|duration|bound',k,re.I) and type(v) in (int,float,str) and len(str(v))<200:say('release',k,v)
n=a['counts'][0]
say('matrix int16 bytes',n*20000*2,'one 500 by n float64 workspace',n*500*8)
lines=(rec/'check_visit.txt').read_text(encoding='utf8').splitlines()
say('saved checks lines',len(lines),'observed expected lines',sum(' observed ' in x and ' expected ' in x for x in lines))
begin=''
for i,x in enumerate(lines,1):
    if x.startswith('BEGIN '):begin=i
    if x.startswith('END '):say('evidence',x[4:],begin,i)
    if x.startswith(('independent block observed','saved wrong','saved corrupt','local runtime')):say(i,x)
    if x.startswith('process and port '):say(i,x)
z=rec/'standins'
doc=rec/'standin_files.tsv'
count=0
with doc.open('x',encoding='utf8') as h:
    print('Role\tStatement\tRelative to SC visit\tBytes\tSHA256\tPhysical lines',file=h)
    for p in sorted(z.rglob('*')):
        if not p.is_file():continue
        b=p.read_bytes()
        print('前提','3,4,5',p.relative_to(home),len(b),sha(b),len(b.splitlines()),sep='\t',file=h)
        count+=1
say('standin_files.tsv',sha(doc.read_bytes()),'members',count)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
