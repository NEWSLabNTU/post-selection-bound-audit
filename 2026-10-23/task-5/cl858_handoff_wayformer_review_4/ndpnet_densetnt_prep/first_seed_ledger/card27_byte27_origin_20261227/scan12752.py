from pathlib import Path
import hashlib,re,json
o=Path(__file__).resolve().parent
session=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl'
pattern=re.compile(r'(?i)(?<![\w.-])(?:rm|del|erase|kill|pkill|killall|sudo|rmdir|reboot|shutdown|systemctl|remove-item|move-item|stop-process|git\s+(?:push|reset|clean)|unlink|rmtree|truncate|drop\s+table)\b')
print(session.name,'continuation L3069 through cutoff, tools and original orders only')
j=0
with (o/'records/commands12752.jsonl').open('x',encoding='utf8') as dest:
    for i,raw in enumerate(session.open(encoding='utf8'),1):
        if i<3069:continue
        obj=json.loads(raw)
        if obj['type']!='response_item':continue
        p=obj['payload']
        if i in (3112,3171):
            print('ORDER',i,obj['timestamp'],p['output'].split('<input>')[-1].split('**D ')[0].replace('\n',' '))
        if p['type'] not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        j+=1
        h=hashlib.sha256(cmd.encode()).hexdigest()
        print('CALL',j,i,obj['timestamp'],p['name'],h)
        print(json.dumps(dict(line=i,tool=p['name'],time=obj['timestamp'],command=cmd,sha=h),ensure_ascii=False),file=dest)
        for n,l in enumerate(cmd.splitlines(),1):
            if pattern.search(l):print('LEXICAL',i,n,pattern.findall(l))
print('cutoff',i,'calls',j)

