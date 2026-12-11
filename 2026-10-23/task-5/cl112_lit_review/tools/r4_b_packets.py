import json,re,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'r3_classification.json').read_text(encoding='utf8'))
start,end=map(int,sys.argv[1:3])
for x in rows:
 n=x['original_index']
 if x['grade']!='B' or not isinstance(n,int) or not start<=n<=end:continue
 p=R/('paper_'+x['id']+'_fulltext.txt')
 print('\n###',n,x['id'],x['title'])
 if not p.exists():print('MISSING PDF TEXT');continue
 s=re.sub(r'<latexit.*?</latexit>','',p.read_text(encoding='utf8'),flags=re.S)
 print(re.sub(r'\s+',' ',s[:3500]))
 matches=list(re.finditer(r'\n(?:[A-Z0-9]+(?:\.[A-Z0-9]+)*[. ]*)?(?:Experimental [Ss]etup|Experiment[s]?|Evaluation [Ss]etup|Datasets?|Benchmark[s]?)[^\n]*\n',s))
 for m in matches[:2]:print('\nSETTING',m.start(),re.sub(r'\s+',' ',s[m.start():m.start()+3000]))
 if not matches:print('SETTING NOT AUTOLOCATED')
