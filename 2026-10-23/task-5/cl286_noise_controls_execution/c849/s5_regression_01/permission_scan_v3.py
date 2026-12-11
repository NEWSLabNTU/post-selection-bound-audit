"""Recognize literal executable calls outside JS strings/comments and pair call IDs."""
import json,re
from pathlib import Path

def masked_js(code):
    out=list(code);i=0
    while i<len(code):
        start=i
        if code.startswith('//',i):
            j=code.find('\n',i);i=len(code) if j<0 else j
        elif code.startswith('/*',i):
            j=code.find('*/',i+2);i=len(code) if j<0 else j+2
        elif code[i] in ('"',"'",'`'):
            q=code[i];i+=1
            while i<len(code):
                if code[i]=='\\':i+=2;continue
                if code[i]==q:i+=1;break
                i+=1
        else:i+=1;continue
        out[start:i]=' '*(i-start)
    return ''.join(out)

def literal_calls(code):
    mask=masked_js(code);calls=[]
    for match in re.finditer(r'\btools\.exec_command\s*\(\s*\{',mask):
        start=match.end()-1;level=0;end=None
        for i in range(start,len(mask)):
            if mask[i]=='{':level+=1
            elif mask[i]=='}':
                level-=1
                if not level:end=i;break
        if end is None:continue
        fields={}
        for key in ('cmd','sandbox_permissions'):
            matches=list(re.finditer(r'(?:"'+key+r'"|\b'+key+r')\s*:',code[start:end]))
            m=next((m for m in matches if mask[start+m.end()-1]==':'),None)
            if m:
                colon=start+m.end()
                literal=code[colon:].lstrip()
                if literal.startswith('"'):
                    try:fields[key]=json.JSONDecoder().raw_decode(literal)[0]
                    except ValueError:pass
        if len(fields)==2:calls.append(fields)
    return calls

def pair(request,returns,command):
    calls=literal_calls(request.get('arguments',''))
    exact=[c for c in calls if c==dict(cmd=command,sandbox_permissions='require_escalated')]
    paired=[r for r in returns if r['payload'].get('call_id')==request.get('call_id')]
    successful=[]
    for r in paired:
        for block in r['payload'].get('output',[]):
            if not isinstance(block,dict):continue
            try:body=json.loads(block.get('text',''))
            except ValueError:continue
            if isinstance(body,dict) and body.get('exit_code')==0 and 'local_unit_returncode 0' in body.get('output',''):successful.append(r['line'])
    return dict(matched=len(exact)==1 and bool(successful),executable_matches=len(exact),paired_returns=len(paired),successful_return_lines=successful)

if __name__=='__main__':
    D=Path(__file__).resolve().parent;T=D.parents[2]
    original=json.loads((T/'cl861_cl286_s4_gate/PERMISSION_RECONSTRUCTED.json').read_bytes())
    cmd=original['exact_command'];request=original['request'];returns=original['tool_returns']
    cases=[]
    def check(name,req,ret,want):
        observed=pair(req,ret,cmd)
        cases.append(dict(case=name,expected=want,observed=observed['matched'],detail=observed))
    check('actual executable and matching return',request,returns,True)
    fake=dict(request,arguments='text(await tools.apply_patch('+json.dumps(request['arguments'])+'));')
    check('source string is not executable approval',fake,returns,False)
    check('comment is not executable approval',dict(request,arguments='/*'+request['arguments']+'*/'),returns,False)
    wrong=[dict(r,payload=dict(r['payload'],call_id='different-call')) for r in returns]
    check('mismatched return identity',request,wrong,False)
    check('missing return',request,[],False)
    check('wrong command',dict(request,arguments=request['arguments'].replace('run_approved.py','different.py')),returns,False)
    result=dict(cases=cases,passed=all(r['expected']==r['observed'] for r in cases),scope='Literal double-quoted command properties in actual tools.exec_command calls. Dynamic JS is left unresolved, never treated as approved.')
    with (D/'PERMISSION_SCANNER_CHECKS_r3.json').open('x') as f:json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2));raise SystemExit(0 if result['passed'] else 1)
