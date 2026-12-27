"""PC arithmetic only. No job calls, no active bindings or new observations."""
from pathlib import Path
import ast,hashlib,json,re
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def stage_margin(net,strict,listed,extra,concurrent):
    """Conditional slack under both rules, with independently inclusive HP estimates.
    unbound inputs never receive a zero charge. Strict and stage totals are alternatives.
    concurrent = still-to-arrive WF + other CPU reads + intake, net of existing occupancy.
    """
    if any(type(x)!=int or x<0 for x in (net,strict,listed,extra,concurrent)):return None
    return net-1-max(strict,listed+extra)-concurrent

def main():
    d=Path('cl_mainline_next_after1318_20261217')
    f=d/'NEXT_KEYAN10_AFTER_CL1318_r2.md'
    c=d/('CLAIMS_'+f.stem+'.txt')
    eq('dispatch',sha(f.read_bytes()),'41e5ce7c9434d70adcc6ee22a649d54fe4c88f2f4a71aa194906a96a810a211e')
    eq('claims',sha(c.read_bytes()),'a9fdf5e2baaf34cd9b7e2ce091643df4b8012cc0253aaa2ef671dafa549c5eba')
    lines=c.read_text(encoding='utf-8-sig').splitlines()
    eq('bound',(lines[1].split()[-1],lines[-1]),(sha(f.read_bytes()),'RESULT: PASS'))
    root=Path('cl131_post_seed2_tools/phase_b/ssh_log/9669_10.4.42.241')
    m=json.loads((root/'meta.json').read_bytes())
    eq('rc',(m['host'],m['n'],m['rc']),('10.4.42.241',9669,0))
    raw=(root/'stdout.txt').read_bytes()
    eq('out',sha(raw),m['stdout_sha256'])
    eq('err',m['stderr_sha256'],sha(b''))
    eq('request',sha((root/'request.txt').read_text(encoding='utf8').encode()),m['request_sha256'])
    eq('prior admin',sha(Path('cl1318_hp_origin/admin18.sh').read_bytes()),m['request_sha256'])
    obs=raw.decode('ascii').splitlines()
    eq('PC capture',(D/'records/current.txt').read_text(encoding='utf-8-sig').splitlines()[:len(obs)]==obs,True)
    eq('identity',obs[2:4],['newslab-server-241','1000090'])
    code=ast.parse(Path('cl1313_hp_origin/operator_inputs.py').read_bytes())
    def literal(key):
        return ast.literal_eval(next(n.value for n in code.body if isinstance(n,ast.Assign) and n.targets[0].id==key))
    gpu=obs[0].split(', ')
    eq('gpu',gpu[:2],['0',literal('GPU')])
    end=obs.index('END_COMPUTE')
    eq('runtime',{Path(t.split()[1]).name:t.split()[0] for t in obs[end+2:end+5]},literal('BINARY'))
    data=json.loads(obs[end+1])
    print('time',obs[1],'compute',obs[5:end],'empty required before P',end==5)
    print('limits',data['rlimits'],data['levels'],'observer fd room',data['rlimits']['NOFILE'][0]-data['fd_used'])
    print('mounts',data['filesystems'])
    disk=data['filesystems']['/home']['avail']
    print('home physical minus HP floor',disk-2**31,'also minus B3 minimum if still incoming there',disk-2**31-29030141952)
    ram=data['ram']['MemAvailable']
    vram=int(gpu[3])*1048576
    print('vram',vram,'single model + I/O plus dense score remaining strict',vram-6026776-9305088-754974720-1)
    pins=json.loads(Path('cl1312_hp_origin/files.json').read_bytes())
    core='cl1306_keyan10/auto/core/'
    for t in [core+k+'.py' for k in ('policy','runner','pair','transport','observe')]+['cl1307_hp_heldout/parent_r2.py','cl1307_keyan10/hp/dispatch.py']:
        eq(t,sha(Path(t).read_bytes()),pins[t])
    phases=Path('cl1315_hp_origin/records/audit.txt').read_bytes()
    eq('prior table',sha(phases),'c10a6c4249a00cbc15390104a8aab26a4c6cdbac1ca7ffaa33c69c02497fe9ac')
    rows={k:int(v) for k,v in re.findall(r'^phase (\w+) (\d+) remaining',phases.decode('utf-8-sig'),re.M)}
    eq('stage rows',len(rows),15)
    strict=74987715475
    wf=7144328420
    combo=42229316
    prior=116517183488
    def ceilings(x):return (x-strict-1,x-strict-1-wf,x-strict-1-wf-combo)
    for time,x in [('20:33:12',prior),('20:58:56',121366241280),('21:18:01',ram)]:
        print('strict ceilings HP / WF / WF+retained',time,x,ceilings(x))
    eq('snapshot strict retained',ceilings(ram)[2],36447775044)
    eq('one byte slack rule',stage_margin(ram,strict+combo,rows['pair1'],0,wf+36447775044),0)
    eq('one too many',stage_margin(ram,strict+combo,rows['pair1'],0,wf+36447775045),-1)
    eq('unknown intake',stage_margin(ram,strict,rows['pair1'],0,None),None)
    output=128*(6*60*5+6)*4
    block=2*8380416+4*output
    eq('previous pair of outputs',2*output,1849344)
    eq('host conditional batch allowance',block,20459520)
    scratch=5734*(24+480+240+1)
    print('selected scratch per live CPU if additive',scratch)
    print('A1 theoretical reuse',41034794+35590204+41292947-4672490)
    print('sensitivity HP+WF+retained+B128 if entirely incremental',ceilings(ram)[2]-block)
    print('sensitivity WF+retained plus distinct WF O and RNG storage',ceilings(ram)[2]-213864216-937280000)
    print('conditional listed rows only. The two ceilings are alternative constraints, never additive.')
    print('stage listed selected_scenario sub_total stage_space_with_WF strict_space_with_WF_retained unknown_receiver_or_unbounded_cost')
    for name,listed in rows.items():
        add=0
        if name.startswith('load'):
            i=int(name[-1])
            # One possible extra stream on the shard OR later combo delta.
            add=(i-1)*scratch+max(41478758,(0,18654918,42229316)[i-1])
        elif name=='cpu3':add=3*scratch
        elif name.startswith('weight'):add=12053552
        elif name.startswith('pair'):add=block
        elif name.startswith('send'):add=3*12000
        print(name,listed,add,listed+add,ram-wf-listed-add-1,ceilings(ram)[2],'UNBOUND')
    print('after guest, raw observer files <=',(15+7+16)*2**20,'excluding parse and retained pages')
    print('HOLD, conditional arithmetic only. No operational candidate imported.')
    src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
    print('Own visible tool inputs, 4010 through this audit. Subsequent documentation, hashing and gate excluded.')
    with src.open('rb') as stream:
        for line in stream:
            if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
            z=json.loads(line)
            if z.get('ordinal',0)<4010 or z.get('type')!='response_item' or z['payload'].get('type')!='custom_tool_call':continue
            q=z['payload'].get('input','')
            print('tool',z['ordinal'],sha(q.encode()),re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q))
if __name__=='__main__':main()
