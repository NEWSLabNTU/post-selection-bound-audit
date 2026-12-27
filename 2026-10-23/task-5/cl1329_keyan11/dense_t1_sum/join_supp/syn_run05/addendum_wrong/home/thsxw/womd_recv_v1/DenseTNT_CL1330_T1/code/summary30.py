"""241 only. Project two committed aggregate records under a separate explicit
T1 export endorsement. No source, result directory or per-seed receipt access.
Caller supplies the verified GO and terminal chain from admin24.exit."""
import math,re,stat,os
from leg24 import need,read,ident
S=(20261006,20261007,20261008)
ORDER=('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0')
LABELS=('B','W3','B-W3','W4','B+W4','W2','W1','B+W1')
HEAD=('model dataset member W2_mm net_improve_mm net_avoid_mm h_S_mm h_N_mm p_mm q_mm '
      'cost_improve_mm cost_avoid_mm R_mm N6_positive_mm N6_negative_mm N6_abs_mm '
      'oracle_positive_mm oracle_negative_mm D_A_mm T_off_mm D_off_mm N_A_vs_C_mm '
      'u_off_mm v_off_mm a_A_mm b_A_mm R_A_mm absD_A_mm absY_A_mm S_acted '
      'empty_double_fallback windows D_A_status').split()
POLICY='DenseTNT-T1-internal-primary8-supplement33'
def number(x):
    need(type(x) in (int,float) and math.isfinite(x))
    return x
def groups(seeds):
    need(type(seeds) is list and all(type(s) is int for s in seeds) and seeds==[s for s in S if s in seeds])
    return [[s] for s in seeds]+([seeds] if len(seeds)>1 else [])
def primary(body):
    need(set(body)=={'passing','rows'})
    passed=body['passing'];blocks=groups(passed)
    rows=body['rows'];need(type(rows) is list and len(rows)==8*len(blocks))
    output=[];points=[]
    for i,ids in enumerate(blocks):
        joint=len(ids)>1
        label=('two' if len(passed)==2 else str(len(passed)))+' of three registered seeds pass'
        for j,(tag,name) in enumerate(zip(ORDER,LABELS)):
            cell=rows[8*i+j];need(type(cell) is list and len(cell)==2 and cell[0]==name)
            r=cell[1]
            need(type(r) is list and len(r)==13 and r[:6]==['DenseTNT',label,'F0-29','mm','joint' if joint else 'seed',ids])
            need(r[7]==tag and (number(r[6])>=0 if joint else r[6] is None))
            v,ci,n,state,status=r[8:]
            if status=='training unavailable':
                need(j in (1,2) and v is ci is n is state is None)
            else:
                number(v);need(type(n) is int and n>=0)
                if n:
                    need(ci is None and status=='interval unavailable')
                else:
                    need(type(ci) is list and len(ci)==2 and number(ci[0])<=number(ci[1]) and status=='available')
                need(state in ('A','B','C','D','E') if joint and not n and j in (1,3,5,6) else state is None)
            if tag=='W2':points.append(v)
            output.append([name,['DenseTNT',label,'F0-29','mm','joint' if joint else 'seed',ids,r[6],tag,v,ci,n,state,status]])
    return dict(passing=passed,rows=output),points
def supplement(text,passed,points):
    need(type(text) is str and len(text)<=65536 and text.endswith('\n') and '\r' not in text)
    lines=text[:-1].split('\n');blocks=groups(passed)
    need(lines[0].split('\t')==HEAD and len(lines)==1+len(blocks))
    rows=[]
    for i,ids in enumerate(blocks):
        r=lines[i+1].split('\t')
        need(len(r)==33 and r[:3]==['DenseTNT','WOMD','mean' if len(ids)>1 else str(ids[0])])
        def scalar(cell):
            if not cell:return None
            need(len(cell)<48 and re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?(?:e[+-]?[0-9]+)?',cell))
            return number(float(cell))
        values=list(map(scalar,r[3:29]))
        need(values[0]==points[i])
        counts=[]
        for cell in r[29:32]:
            need(not cell or re.fullmatch('[0-9]{1,5}',cell))
            counts.append(int(cell) if cell else None)
        if r[32]=='same_read':
            need(all(v is not None for v in values[15:21]))
            a,e,n=counts
            need(n is not None and a is not None and 0<=a<=n<=5858*len(ids))
            need(e is None or 0<=e<=n-a)
            status='same_read'
        else:
            need(r[32].startswith('absent:') and all(v is None for v in values[15:]+counts))
            status='absent'  # Never release arbitrary exception strings.
        rows.append(r[:3]+values+counts+[status])
    return dict(fields=HEAD,rows=rows)
def project(root,u,go,ret):
    need(u['paper_scope']==POLICY and u['scope']==u['private_scope']=='T1')
    need(ret['stage']=='241' and ret['release'] is False)
    j=root/'reader-journal'
    def owned(p):
        a=p.lstat()
        need(stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o700)
    owned(j)
    need(j.resolve(strict=True)==j and root.resolve(strict=True)==root)
    def get(k,h):
        owned(j/(k+'.done'))
        a=(j/k).lstat()
        need(stat.S_ISREG(a.st_mode) and 0<a.st_size<=131072)
        x=read(j/k)
        need(ident(x)==h and x['stage']==k and x['attempt']==u['attempt'] and x['grant']==go['reader'])
        return x
    done=get('complete',ret['receipt']);chain=done['body']
    need(done['previous']==chain['supplement'])
    p=get('primary',chain['primary']);s=get('supplement',chain['supplement'])
    need(s['previous']==s['body']['primary']==chain['primary'] and p['config']==s['config']==done['config'])
    main,points=primary(p['body'])
    try:
        side=supplement(s['body']['tsv'],main['passing'],points)
    except (ValueError,KeyError,TypeError,RuntimeError,OverflowError,IndexError):
        side=None   # Invalid supplemental projection never suppresses a verified primary.
    return dict(primary=main,supplement=side)
