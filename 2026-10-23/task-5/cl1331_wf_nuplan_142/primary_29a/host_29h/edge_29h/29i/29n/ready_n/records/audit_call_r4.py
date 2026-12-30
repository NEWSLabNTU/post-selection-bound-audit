"""v4 scan of Codex PC captures and the bound CL131 administrative output. No invocation."""
from pathlib import Path
from hashlib import sha256
import contextlib
import traceback
import json
import re

R=Path(__file__).resolve().parent
D=R.parent
T=D.parents[6]
B=T/'cl_mainline_coord_resume_20261226/takeover'
W=T/'cl131_post_seed2_tools/phase_b/ssh_log/12832_10.4.42.241'
DOC='P09_SOFTWARE_29N_r4'
PIN='d84c7a3d720caf5a017d35c41b817529cc1b807598fefb0d64a1cc60b5d45b97'
CLAIM='c57a53583ef4179151c1433aa0dbddfbb52fd33035bc3a71833fd4342e5293d4'
PAT=re.compile(r'(?im)(?:^|[;|&{(])\s*((?:rm|ri|del|erase|remove-item|move-item|rename-item|'
               r'copy-item|set-content|clear-content|rmdir|mv|rd|format-volume|diskpart|'
               r'stop-process|taskkill|kill|start-process|invoke-expression|invoke-command|'
               r'curl|wget|ssh|scp|sftp|sudo|git|wsl|ssh_log(?:\.py)?))(?=$|[\s;|}])')


def h(buf):
    return sha256(buf).hexdigest()


def eq(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise AssertionError(name)


def main():
    file=Path(__file__)
    before=h(file.read_bytes())
    session=(R/'pc_raw_r4.json').read_bytes()
    eq('commands pin',h(session),'62f9571674be0e3ebd590d6550c35cdf883354bea18da041ce0a50841c976476')
    data=json.loads(session)
    eq('commands',[row['n'] for row in data['commands']],list(range(29,44)))
    eq('expected PC items absent',data['expected_but_missing'],[])
    paper=B/(DOC+'.md')
    side=B/('CLAIMS_'+DOC+'.txt')
    order=paper.read_bytes()
    proof=side.read_bytes()
    eq('approval',h(order),PIN)
    eq('approval receipt',h(proof),CLAIM)
    text=order.decode('utf-8-sig')
    lines=proof.decode('utf-8-sig').splitlines()
    eq('v6 step zero',(lines[1],lines[-1]),('draft sha256 after fill: '+PIN,'RESULT: PASS'))
    items=[v.split(' | ') for v in text.splitlines() if re.match(r'C\d+ \| (?:sha|exec) \| ',v)]
    eq('claims with digest',len(items),47)
    eq('plan',lines.count('C6399 PLAN P09.29N.SoftwareOnly.1-3'),1)
    for k,kind,rel,pin in items:
        want=f'{k} {kind} {T/Path(rel).relative_to("T5")} expected {pin} | observed {pin} | MATCH'
        eq('r4 bound receipt '+k,lines.count(want),1)
    captures=data['capture']
    hashes=[s[:64] for s in captures['37'].splitlines() if re.match(r'^[a-f0-9]{64} ',s)]
    eq('direct file count',len(hashes),30)
    eq('direct r4',hashes[:2],[PIN,CLAIM])
    direct=['C3895','C5933','C5937','C6010','C5987','C5988','C6019','C6020','C6049','C6050']
    direct+=[f'C{i}' for i in range(6100,6118)]
    table={k:(T/Path(path).relative_to("T5"),pin) for k,kind,path,pin in items}
    for k,observed in zip(direct,hashes[2:]):
        eq('from precheck '+k,observed,table[k][1])
    for k,kind,rel,pin in items:
        if kind=='exec':
            eq('exec after '+k,h(table[k][0].read_bytes()),pin)
    pre=(R/'sentinel.json').read_bytes()
    accepted=(R/'accepted.json').read_bytes()
    obj=json.loads(accepted)
    eq('precheck',h(pre),'68dd34375b67df6cdd2c73a82552ae8914b726582fc8e902ebd46dea008dfbff')
    eq('PC accepted',h(accepted),'af1673264813004e40db0fe253a1565cbb518a506e2f43954ce378940f941ee3')
    prefix='python -IBS -X utf8 '+(D/'desk_software.py').relative_to(T).as_posix()
    args=' '+DOC+'.md '+PIN+' '+CLAIM
    expected={38:prefix+' before'+args,
              40:'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+(D/'request_software.sh').relative_to(T).as_posix()+' --timeout 180',
              42:prefix+' receive'+args+' '+h(pre)+' 12832 0'}
    eq('one scoped command',text.count(expected[40]),1)
    remote=[]
    for row in data['commands']:
        n=row['n']
        cmd=row['cmd']
        eq('command '+str(n),(row['exit'],PAT.findall(data['prefixes'][row['prefix']]+cmd)),(0,[]))
        if 'Out-File' in cmd:
            eq('preservation '+str(n),'-NoClobber' in cmd,True)
        if 'ssh_log.py ' in cmd:
            remote.append(n)
        if n in expected:
            eq('program '+str(n),cmd.split(' 2>&1')[0],expected[n])
            eq('return '+str(n),'rc=0' in captures[str(n)],True)
    eq('CL131 call numbers',remote,[40])
    eq('real state',(obj['host'],obj['n'],obj['wrapper_rc'],obj['rc'],obj['state'],obj['count']),
         ('10.4.42.241',12832,0,0,'SOFTWARE_ONLY',56))
    eq('start/end', (obj['start'],obj['end']),tuple(json.loads((W/'meta.json').read_bytes())[k] for k in ('start','end')))
    eq('approval scope',(obj['order_sha256'],obj['claims_sha256'],obj['precheck_sha256']),(PIN,CLAIM,h(pre)))
    for leaf,field in [('request.txt','request_record_sha256'),('stdout.txt','stdout_sha256'),('stderr.txt','stderr_sha256'),('meta.json','meta_sha256')]:
        raw=(W/leaf).read_bytes()
        eq(leaf,h(raw),obj[field])
        print(leaf,'lines',len(raw.splitlines()),'bytes',len(raw))
    eq('wire size',table['C6103'][0].stat().st_size,512670)
    eq('wire digest',obj['request_sha256'],table['C6103'][1])
    print('Appendix of premises. Paths relative to T5. See initial premises for unchanged tools/software.')
    for p in [paper,side,table['C6111'][0],table['C6112'][0],R/'desk_before_r4.txt',R/'sentinel.json',
              R/'original_ssh_r4.txt',W/'request.txt',W/'stdout.txt',W/'stderr.txt',W/'meta.json',R/'desk_receive_r4.txt',R/'accepted.json',R/'pc_raw_r4.json']:
        print('premise 5',p.relative_to(T).as_posix(),h(p.read_bytes()))
    print('context: order-only references beyond direct list were compared to the pinned r4 CLAIMS text, not opened. Shared index appended only by original CL131. No inside-host records.')
    print('tools: audit_ready.py and its outputs, audit_call_r4.py itself, gate and audit outputs and readback after cutoff. No network beyond 40.')
    eq('self',h(file.read_bytes()),before)
    print('PASS PC records through the real single issue. No service activation inferred.')


if __name__=='__main__':
    with (R/'audit_call_r4.txt').open('x',encoding='utf-8') as out:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
