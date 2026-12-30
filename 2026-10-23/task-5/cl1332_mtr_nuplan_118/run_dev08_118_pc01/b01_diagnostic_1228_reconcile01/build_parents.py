"""Generate only unbound templates from the two sealed r2 templates. No operator entry is called."""
import ast,contextlib,difflib,hashlib,sys,traceback
from pathlib import Path
W=Path(__file__).resolve().parent
H=W.parent/'b01_diagnostic_1228_r2'
BOUND_T={'D01':'54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec','F01':'e104672dc21fcfb3b7b13596914a34a802804f7618e55a72d520e9a195bd3a48','J01':'2eabda1ad2acc1107a4546e12538bbbc356142141b9b6279b20afe4ae113aee1'}
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(tag,a,b):
    print(tag,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(tag)
def take(p,pin):
    b=p.read_bytes()
    eq(p.name,sha(b),pin)
    return b.decode()
def put(f,text):
    b=text.encode()
    with (W/f).open('xb') as stream:stream.write(b)
    eq(f,sha((W/f).read_bytes()),sha(b))
def sub(s,a,b):
    eq('exact splice '+a[:41],s.count(a),1)
    return s.replace(a,b)
def pack(s):
    v=ast.literal_eval(s.splitlines()[-3].split('=',1)[1])
    for k,(text,d) in v.items():eq('package '+k,sha(text.encode()),d)
    return v
def main():
    verifier=take(W/'READ_EXISTING_G01.sh','8de91573c1876499781ea63c1f9aa7e47b2117eea28cec68968a7c452f63992d')
    helpers=take(W/'later_links.py','8bb1be1284af74efc01d4c602213df646921b10143cd78f091a784c768627d29')
    kernel=take(W/'existing_g01.py','93969403e9e976b1279306e8600330b012b82610ee28194272fc845cfbcbc221')
    bound=next(l for l in verifier.splitlines() if l.startswith('BOUND='))
    c=ast.literal_eval(bound[6:])
    eq('G source binding',c['request'],'dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086')
    eq('G log binding',c['record'],'7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b')
    d=take(H/'REQ_D01.sh',BOUND_T['D01'])
    dp=pack(d)['precision28.py']
    eq('D emits orders','orders_sha256=a.orders_sha' in dp[0],True)
    common=(kernel[kernel.index('import hashlib'):kernel.index('def g_validate(')]+bound+'\n'+
            'F_BUNDLE='+repr(c['source']['sources'])+'\nD_PROGRAM='+repr(dp[1])+
            "\nG_PARTS='@G01_PARTS@'\n"+helpers)
    diffs=[]
    for stage in ('F01','J01'):
        name='REQ_'+stage+'.sh.in'
        old=take(H/name,BOUND_T[stage])
        bundle=pack(old)
        eq('F/G/J same worker',bundle['neighbours28.py'][1],c['source']['sources']['neighbours28.py'])
        if stage=='F01':eq('F software',{k:v[1] for k,v in bundle.items()},c['source']['sources'])
        eq('SHA from order bytes',"need(G.sha(raw) == a.orders_sha, 'order list digest')" in bundle['neighbours28.py'][0],True)
        eq('identity absent in actual manifest','orders_sha256=' in bundle['neighbours28.py'][0],False)
        a=old.index('def parent(stage,pin,active):')
        b=old.index('def metadata(stage):',a)
        s=old[:a]+common+old[b:]
        s=sub(s,'def collect(w,stage,n,rc,active,parents,job,prog):','def collect(w,stage,n,rc,active,parents,job,prog,spec,prior):')
        s=sub(s,"        need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'result identity')",
"""        if stage=='F01':
            need(n==3,'F workers')
            fm,fr,pins=f_identity(parents,g_read(w/'source.json'),g_read(w/'process.exit.json'),
                                   g_read(sp),g_read(rp),active)
            need(g_sha(g_encode(fm,True))==conclusion['summary'] and g_sha(g_encode(fr,True))==rows_sha,'same F result')
            conclusion.update(**pins)
            parts_now=[]
        else:
            need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'result identity')""")
        s=sub(s,"            if stage=='F01':\n                need([c['precision']",
"""            if stage=='F01':
                parts_now.append(part)
                need([c['precision']""")
        s=sub(s,"        if stage=='F01':need(len(m['controls'])==2*n,'control count')",
"""        if stage=='F01':
            need(len(m['controls'])==2*n,'control count')
            f_partitions(parts_now,g_support(spec,(100,32,4),n),prior['G01'][3],fm,fr)
            checked(wd('G01')/'result/ROWS.json',parents['G01']['rows'])""")
        s=sub(s,"        need(prior['F01'][2]['parents']['G01']['proof']==parent_pins['G01'],'wrong geometry lineage')",
"""        need(prior['F01'][2]['parents']['G01']['proof']==parent_pins['G01'],'wrong geometry lineage')
        tied_parents(prior,parent_pins)""")
        s=sub(s,'    result=collect(w,stage,workers,rc,active,parents,job,sources[prog][1])',
"""    result=collect(w,stage,workers,rc,active,parents,job,sources[prog][1],spec,prior)
    if stage=='J01':
        checked(wd('F01')/'result/SUMMARY.json',parents['F01']['summary'])""")
        eq('identical embedded programs, resources, command tail & parent symbols',s.splitlines()[-3:]==old.splitlines()[-3:],True)
        eq('identical launch',s[s.index("    mode={'D01'"):s.index('    result=collect(')]==old[old.index("    mode={'D01'"):old.index('    result=collect(')],True)
        eq('untouched shell, budget and data profile',s[:a]==old[:a],True)
        compile('\n'.join(s.splitlines()[4:-1]),name,'exec')
        new='LINKED_'+stage+'.sh.in'
        put(new,s)
        diffs.extend(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile=name,tofile=new,n=0))
    put('outer_parents.diff',''.join(diffs))
if __name__=='__main__':
    with (W/'records/build_parents.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
