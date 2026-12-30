from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local transcript through captured offset, no access to other thread tools by this scanner.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='Reassess WOMD fixed search after 28G'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|claude_128_once|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if line_i<=31651 or (not active and b'user' not in raw):continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '你的数全对，我另写程序重算过' in str(p):
            active=True
            start=line_i
        if not active:continue

        if p.get('type') in ('custom_tool_call','function_call'):
            arg=p.get('input') or p.get('arguments') or ''
            calls.append((line_i,p.get('name'),len(arg),sha256(arg.encode()).hexdigest(),pattern.findall(arg)))
print('start end',start,line_i,'malformed observed',bad,'expected []')
print('coverage from marker in source',active,'if marker absent cover manually')
for row in calls:print('tool line name chars sha256 pattern_hits',*row)
print('Nested helpers and calls after cutoff require manual accounting. Calls count',len(calls))
print('No other session, registration, data, product, or output examined by this scan.')

for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())
print('END INVENTORY')
from math import isclose
home=Path(__file__).parent
r=(home/'records'/'audit.txt').read_bytes()
obs=sha256(r).hexdigest()
pin='bfba8de2c4f3f9c8c175fd267333ed61d247bcc6708c2322c1384a63165d68b0'
print('audit output observed',obs,'expected',pin)
assert obs==pin
rows=r.decode('utf-8-sig').splitlines()
print('Approximate independent across bins, within-bin model contrasts keep their paired uncertainty. Compare to the stated rounded results.')
q=Path(r"cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt").read_text(encoding="utf-8-sig").splitlines()
for x in rows:
    if x.startswith(('SINGLE ','PAIRS ')) and 'columns:' not in x:
        typ,m,k,*v=x.split()
        vs=list(map(float,v))
        tag=m+(' -AutoBot' if typ=='PAIRS' else '')+' '+k+' '
        expected=next(z for z in q if tag in z).split(tag)[1]
        observed='%.2f [%.2f, %.2f]'%tuple(vs[2:5])
        print('rough',tag,'observed',observed,'expected',expected)
for i in ['flat','left','right']:
    x=[float(next(l for l in q if 'LENGTH ONLY '+i+' '+m+' rise' in l).split('predicted ')[1].split()[0]) for m in ['NDPNet','Wayformer']]
    print('Paired same scenario label',i,'NDPNet and Wayformer',x,'WF minus ND pp based on rounded outputs',round(x[1]-x[0],2))
print('Observed point target WF minus ND pp',float(rows[46].split()[5])-float(rows[39].split()[5]))
print('No fitted parameters or simulations recovered or rerun.')
print('Provenance of failed historic item: off-digest receipt, not accepted.')
b=Path(r'cl1329_keyan11\b2_1226\deliv\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226.txt')
hist=b.read_text(encoding='utf-8-sig').splitlines()
print('Receipt version:',hist[1],hist[-1])
print('Reasons:',*[l.split(':')[0] for l in hist if 'code assertion without claim' in l])
b=Path(r'cl_mainline_board6_20261225\CLAIMS_MAINLINE_BOARD_6_20261226_r5.txt')
print('What board accepted:',next(x for x in b.read_text(encoding='utf-8-sig').splitlines() if x.startswith('C42 sha ')))
print('Former receipt not used to validate scientific outputs.')
