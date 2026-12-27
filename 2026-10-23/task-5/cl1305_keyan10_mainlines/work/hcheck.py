from context5 import *
import ast,math,collections,difflib
# Only parse protocol declarations. Never import the decoder nor any provider.
src=doc('I09')
schema=ast.literal_eval('\n'.join(src[14:48]).split('=',1)[1].strip())
extra=ast.literal_eval('{\n'+'\n'.join(src[50:54])+'\n}')
for a in ('n6','s'):
    schema.update((a+'.'+k,v) for k,v in extra.items())
for a in ('m1','m2'):
    for name in ('grid','row','tau'):schema[a+'.ref_n6_'+name]=schema['n6.'+name]
bound={a+'.ref_n6_'+m for a in ('m1','m2') for m in ['grid','row','tau']}|{'n6.'+m for m in ['grid','row','tau']}|{k for k in schema if k.startswith('n6_1se.')}|{'pdiff.n_updates'}
proj=set('cmed.p3_cuts cmed.p10_cuts cmed.p3_occupied cmed.p10_occupied cmed.p3_median cmed.p10_median n6.V n6.b_mm n6.kappa n6.layer_occupied s.lam'.split())|{a+'.'+m for a in ('s','n6') for m in ('mu','safe_sd','keep','beta','ybar','tau')}
q=readtsv(identify('K19'))
assert {x['field'] for x in q}==set(schema) and len(schema)==len(q)==56
assert {x['field'] for x in q if x['I09 L112-128']=='yes'}==bound and len(bound)==17
assert {x['field'] for x in q if x['calculation after projection']=='inside only'}==proj and len(proj)==23
assert bound&proj=={'n6.tau'}
t=[('field','dtype','shape','array_bytes','decl_line_I09','binding_I09_112_128','project','pin')]
for x in q:
    k=x['field'];d,s=schema[k];size=int(d[-1])*math.prod(s)
    t.append((k,d,'x'.join(map(str,s)),size,x['I09 definition'],int(k in bound),int(k in proj),sha(identify('I09'))))
tab('auto/SCHEMA56.tsv',t)
proj_bytes=sum(r[3] for r in t[1:] if r[6])
print('layout vs projected bytes per seed',sum(r[3] for r in t[1:]),proj_bytes)
for j in range(3):
    assert row('HH'+str(j+13),15).split()[3]==row('A21',14+j*4).split()[-1]
diff=''
for k in ['K04','K05','K06','K14','K15','K16','K17','K18','HH39','HH43']:
    p=identify(k);s0=p.read_text('utf8');s=s0
    if k=='K04':
        s=s.replace('import hashlib,socket','import hashlib,socket\nfrom . import interface')
        s=s.replace('fields.validated_projection)','interface.project)')
        s=s.replace('        workers={}; paths={}','        interface.before(run,roster,second)\n        workers={}; paths={}')
        s=s.replace('            workers[seed]=proc,parent','            interface.peer(run,proc,seed)\n            workers[seed]=proc,parent')
        s=s.replace('        need(run.confirm_all_three_historical_checks()', '        interface.barrier(run,workers)\n        need(run.confirm_all_three_historical_checks()')
        s=s.replace('            proc.authorize_device_once()', '            interface.peer(run,proc,seed)\n            proc.authorize_device_once()')
        s=s.replace('        run.commit_restricted_summary_only(results)','        interface.close(run,workers,results)')
    elif k=='K16':
        s=s.replace("('H','U'),('H','Fo')","('H','U'),('H','O'),('H','Fo')")
        s=s.replace("if x=='O' and","if 'O' in (x,y) and")
    elif k=='K14':
        s=s.replace("if natural_old==old else None","if set(natural_old)<=set(old) else None")
    elif k=='K06':
        s=s.replace("np.isfinite(v).all() or np.isposinf(v).all()","not np.isnan(v).any()") # +/- infinity are original grid endpoints
    elif k=='HH43':
        s=s.replace('    out={}', '    out={};used=[]').replace('        d=np.dtype(dtype)','        d=np.dtype(dtype)\n        require(all(stop<=l or hi<=start for l,hi in used))\n        used.append((start,stop))')
    ast.parse(s)
    diff+=''.join(difflib.unified_diff(s0.splitlines(True),s.splitlines(True),k+'/'+p.name,'candidate/'+p.name))
    out('auto/core/'+p.name,s)
out('auto/OVERLAY.diff',diff)
out('auto/core/spec.py','"""Derived declarations. No authority."""\nEXPECTED='+repr(schema)+'\nBINDING='+repr(tuple(sorted(bound)))+'\nALLOW='+repr(tuple(sorted(proj)))+'\n')
q=[('item','bytes','interpretation')]
for k,n in [('resident known part',77468840271),('projected field copies',3*proj_bytes),('36 F0 columns conservative 3 views',3*14451*36*8),('cert packed one comparison',14451*5*30*8),('H reply digests compact',14451*32),('fixed index 48 bytes per physical O/U pair and extras',48*(9446433+36729))]:
    q.append((k,n,'allocation scenario unmeasured'))
n=sum(r[1] for r in q[1:])
q.append(('scenario sum',n,'not RSS, excludes Python objects, scratch, actual libraries, other processes'))
for t,v in [('low rounded',87038000000),('high rounded',92758000000),('02:11:19',int(row('YS01',10).split()[-1]))]:
    q.append((t,v-n,'remaining before other costs'))
print(q[-4:])
tab('auto/PEAK.tsv',q)
