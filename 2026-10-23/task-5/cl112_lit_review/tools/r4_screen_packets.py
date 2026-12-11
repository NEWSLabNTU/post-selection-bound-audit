import re,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
for pid in sys.argv[1:]:
 s=(R/('paper_'+pid+'_fulltext.txt')).read_text(encoding='utf8')
 s=re.sub(r'<latexit.*?</latexit>','',s,flags=re.S)
 print('\nPAPER',pid,'CHARS',len(s))
 print(re.sub(r'\s+',' ',s[:2300]))
 for m in list(re.finditer(r'(?i)(?:\n[^\n]{0,20}(?:experimental setup|experimental settings|experiments|datasets)[^\n]*\n)',s))[:2]:print('SETTING',m.start(),re.sub(r'\s+',' ',s[m.start():m.start()+2400]))
 for m in list(re.finditer(r'(?i)random.*(?:agent|neighbo)|(?:agent|neighbo).*random|remove.*(?:agent|neighbo)|mask.*(?:agent|neighbo)|perturb.*(?:agent|neighbo)',s))[:5]:print('ACTION',m.start(),re.sub(r'\s+',' ',s[max(0,m.start()-350):m.start()+600]))
