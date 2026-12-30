"""Read only own turn and prior unscanned tail copied from Codex commandExecution."""
from pathlib import Path
import re,json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_and_run import O,T,eq,sha
D=O.parent
old=D/'HANDOFF_JOIN_N.md';new=O/'HANDOFF_JOIN_N_r2.md'
dispatch=T/'cl_mainline_coord_resume_20261226/takeover/ENGINE_29O_CG_DIRECTION_AND_KEEPER.md'
for x,verdict in ((dispatch,'PASS'),(old,'REFUSE'),(new,'PASS')):
    r=x.with_name('CLAIMS_'+x.stem+'.txt').read_text('utf-8-sig').splitlines()
    eq(x.name+' digest','draft sha256 after fill: '+sha(x) in r,True)
    eq(x.name+' status',r[-1],'RESULT: '+verdict)
    if verdict=='REFUSE':
        eq('historic only',('flags: 1' in r and r[-2].startswith('line 36: expectation without claim tag:')),True)
eq('new exit',(O/'records/o.txt').read_text('utf8').splitlines()[-1],'RESULT: PASS')
pat=re.compile(r'(?i)(?<![\w-])(?:remove-item|rm|rd|rmdir|del|erase|move-item|mv|unlink|rmtree|kill|taskkill|stop-process|shutdown|ssh|scp|curl|wget|git\s+(?:reset|clean|push))(?![\w-])')
for name,rc in (('post_scan_29n',[0]*7+[1,0]),('commands_o',[0]*13)):
    calls=[json.loads(x) for x in (O/'records'/(name+'.jsonl')).read_text('utf8').splitlines()]
    eq(name,[x['exitCode'] for x in calls],rc)
    for i,x in enumerate(calls,1):
        group=('工具' if name.startswith('post') and i!=8 else '前提 1' if i<=7 or name.startswith('post')
               else '前提 2/3')
        print(name,i,group,x['id'],'tokens',pat.findall(x['command']))
print('RESULT: PASS')
