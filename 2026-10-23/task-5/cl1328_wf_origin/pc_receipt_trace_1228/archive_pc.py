"""PC archival only. No input, code, report or receipt outside the operator's command history is reopened here."""
import json,re,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
session=Path.home()/'.codex/sessions/2026/12/14/rollout-2026-12-14T20-25-01-01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'
def output(x):return ''.join(e.get('text','') for e in x.get('output',[]) if type(e)==dict)
def record(name,body):
    with (D/'records'/name).open('x',encoding='utf8',newline='\n') as stream:stream.write(body+'\n')
    print(name,h((D/'records'/name).read_bytes()))
old={10138:'original CPU install',10461:'PC approval / installed entry check',10514:'O disposition',10546:'first release and acknowledgement',10811:'K2 receipt',10953:'supplement receipt',11680:'rank decision'}
classes={14152:'1',14159:'1',14166:'1',14173:'1,4',14182:'1,4',14196:'2',14203:'2',14210:'3',14215:'3',14222:'2,3',14229:'3',14236:'2,3',14241:'2,3',14248:'2,3',14255:'4',14262:'1,4'}
scan=['session '+session.name+' | 14146..snapshot EOF | command inputs only, no analysis; raw tokens are not actions',
      'line\tcall\tUTC\tinput_sha256\tflags\tbasenames\trole\tpoint']
hits=re.compile(r'(?<![\w.-])(?:remove-item|move-item|set-content|clear-content|del|rm|rmdir|mv|kill|pkill|sudo|systemctl|unlink|reboot|stop-process|truncate|os.remove|apply_patch|ssh|scp|invoke-webrequest|--script|new-item|createnew|write_bytes)\b|(?<![=\-])>(?![=])',re.I)
names=re.compile(r'(?<![\w.-])[\w.-]+\.(?:json|jsonl|txt|md|tsv|sh|py|ps1|zip)\b',re.I)
prior=['session '+session.name+' | selected prior replies, short administrative excerpts only']
events={}
excerpts=['Same-session source line references. No study data. Each group names the originating tool call line.']
error=[]
before=h(Path(__file__).read_bytes())
print('script start observed',before,'expected',sys.argv[1])
if before!=sys.argv[1]: raise SystemExit('self changed')
with session.open('rb') as src:
    for i,b in enumerate(src,1):
        if i in old:
            m=json.loads(b)['payload']
            if m.get('role')=='assistant' and m.get('phase')=='final_answer':
                a=m['content'][0]['text'].split(''+'~~~')[0].split(chr(96)*3)[0]
                a=re.sub(r'\s+',' ',a).split('**nuPlan')[0]
                if i==10514:a=a.split('永久')[0]+'永久保留 C2 退出码未知。'
                if i==10546:a='WF 正式首读单次签发。#9771 / #9772。两次原口均返回 0。当时尚无阶段退出。'
                if i==10811:a=a.split('三颗均过门')[0]+'三颗均过门。已接收限定对齐项。'
                if i==10953:a=a.split('四组')[0]+'限定 arms、ratios、base.T3。保持 downstream_release=false。'
                if i==11680:a='B 已收。三颗提交核符，全集编号与缓存编号不全同，噪声读取 HOLD。'
                prior.append(str(i)+' '+m['id']+' '+old[i]+' | '+a[:176])
        if i<14146 or b'"type":"response_item"' not in b[:114]:continue
        if b'"type":"custom_tool_call"' in b[:178] or b'"type":"function_call"' in b[:178]:
            row=json.loads(b);p=row['payload'];line=p['call_id'];events[line]=i
            c=p.get('input') or p.get('arguments') or ''
            scan.append('\t'.join(map(str,[i,line,row['timestamp'],h(c.encode()),','.join(sorted(set(hits.findall(c)))) or '-',','.join(sorted(set(names.findall(c)))) or '-',('前提' if i in classes else '工具'),classes.get(i,'-')])))
            if i==14262:error.append('input at '+str(i)+'\n'+c)
        elif i<=14265 and b'"type":"custom_tool_call_output"' in b[:180]:
            item=json.loads(b)['payload']
            n=events.get(item['call_id'])
            if n==14262:
                t=output(item)
                error.append('output at '+str(i)+' | error lines only. Original in place.\n'+t[t.rfind('Select-String:'):].strip())
            if n in [14159,14196,14203,14210,14215,14222,14229,14236,14241,14248,14255,14262]:
                excerpts.append('command '+str(n)+' output '+str(i))
                for s in output(item).splitlines():
                    if not re.search(r'^--- |^C\d+ MATCH$|^([a-zA-Z.0-9_]+:)?\d+ .*?(?:def |files|\.fit\.|\.support|acted|s_choice|arms=|ARMS=|keys=|zero|GATED|support=|stage_private|actS|actD|jch|first_donor|\.reduced|full_actions|scenario_fold|ego_speed|gate\[|records=|phase|stratum_p3|reduction16|validated\(|\.verified_stage|\.commit|\.items\(|\.restore|\.append\(\(slots|\.read_predictions|\.sha256==|\.header|m\.core|\.keep\(|\.pack\(|reduced\.|WF_SUMMARY_ONLY)',s):continue
                    if re.search(r'[a-fA-F0-9]{20,}|/home/|/mnt/|[A-Za-z]:\\|remote|\/private\/',s):continue
                    excerpts.append(s[:215])
scan.append('end '+str(i)+' calls '+str(len(events)))
record('calls.tsv','\n'.join(scan))
record('first_error.txt','\n'.join(error))
record('prior.txt','\n'.join(prior))
record('source_lines.txt','\n'.join(excerpts))
print('script end observed',h(Path(__file__).read_bytes()),'expected',before)
