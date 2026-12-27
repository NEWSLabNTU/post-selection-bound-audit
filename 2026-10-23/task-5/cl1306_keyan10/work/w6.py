from context6 import *
import ast,difflib
D='wayformer/'
diff=[]
def save(k,s):
 p=identify(k)
 ast.parse(s)
 out(D+p.name,s)
 diff.extend(difflib.unified_diff(lines(p),s.splitlines(),'CL1305/'+p.name,'CL1306/'+p.name,lineterm=''))
save('WT04',identify('WT04').read_text('utf8'))
def change(s,a,b,n=1):
 assert s.count(a)==n,a
 return s.replace(a,b)
s=identify('WT06').read_text('utf8')
s=change(s,'def order(site,seed):','''def census(H,ledger,source,reverse=False):
    # Before the first forward. Never infer support from the output itself.
    need(len(source)==len(ledger.windows)==5858)
    seen=set()
    nonempty=empty=actions=F=0
    for fr,c in zip(ledger.windows,source.rows):
        key=fr['window_id']
        need(key not in seen and all(fr[k]==c[k] for k in
             ('window_id','key','slot_ids','candidate_ids','vehicle_day')))
        seen.add(key)
        slots=c['slot_ids']
        n=H.validate_ids(slots,c['candidate_ids'])
        # Count the independent F deletion identities in addition to source occupancy.
        d=[a['slot'] for a in fr['actions'] if a['kind']=='D']
        need(d==list(range(1,n+1)) and n==sum(x is not None for x in slots[1:]))
        need(fr['actions'][0]['kind']=='S0' and fr['batches'][0][0]==0)
        actions+=len(d) if reverse else n
        F+=len(fr['actions'])
        empty+=int(n==0)
        nonempty+=int(n>0)
    need(nonempty+empty==len(seen)==5858 and actions==148468 and F==3150786)
    return dict(windows=len(seen),nonempty=nonempty,empty=empty,actions=actions,references=nonempty)
def tally(expected,windows,blank,checks,count):
    got=dict(windows=windows,nonempty=windows-blank,empty=blank,actions=count,references=checks)
    need(expected==got)
    return got
def order(site,seed):''')
s=change(s,'    model=bound(site,\'ORDER\',seed)\n','')
s=change(s,'    need(site.prove_same_model','    plan=census(H,ledger,source)\n    model=bound(site,\'ORDER\',seed)\n    need(site.prove_same_model')
s=change(s,'count=0;checks=0;seen=set()','count=0;checks=0;blank=0;seen=set()')
s=change(s,'need(out.empty(i,key,count) is True);continue','need(out.empty(i,key,count) is True);blank+=1;continue')
s=change(s,'need(count==148468 and checks==5858 and site.final_process_receipt(seed) is True)\n        return out.finish_separate_manifest(count,checks)','got=tally(plan,len(seen),blank,checks,count)\n        need(site.final_process_receipt(seed) is True)\n        return out.finish_separate_manifest(got)')
s=change(s,'    count=0;last=0','    plan=census(H,ledger,source,True)\n    count=last=blank=windows=0')
s=change(s,'            if n==0:continue','''            windows+=1
            need(w.key==fr['key'] and tuple(slots)==w.slot_ids==tuple(fr['slot_ids']))
            need(H.input_sha(w,w.s0,w.slot_ids)==fr['input_sha256'][0])
            if n==0:
                need(row.reference is None)
                blank+=1
                continue''')
s=change(s,'need(store.exact_eof() and count==148468 and last==5858)','need(store.exact_eof() and store.tally==tally(plan,windows,blank,last,count))')
save('WT06',s)
s=identify('WT05').read_text('utf8')
s=change(s,'from .binding import need,SEEDS,bound','from .binding import need,SEEDS,bound\nfrom .sources import training_inputs,train_list')
s=change(s,'def inventory(f,src,root,bindings):','def inventory(f,src,root,bindings,expected):')
s=change(s,'need(seen==exp and len(names)==sum(exp.values()))','''need(sum(seen.values())==len(names)==expected)
    # Reuse the accepted P8 multiset via its lossless P9 and pinned 0.h5.
    # If the signed receipt includes the original counter, compare that too.
    if bindings is not None:need(seen==exp)''')
s=change(s,"roots=tuple(site.bound_root_names(SEEDS,SHARDS))\n    need(len(roots)==len(set(roots))==100)","roots=train_list(site.root_tsv,site.config_bytes)")
s=change(s,'with site.locked_lzf_and_verified_training_identity(ri,r) as (f,ids,targets):\n            groups,c=inventory(f,ids,r,targets)',"""with training_inputs(r,site.accepted_lzf(ri,r)) as (f,ids,targets):
            groups,c=inventory(f,ids,r['root_id'],targets,int(r['h_count']))""")
s=change(s,"    need(gated)","    need(gated and sum(c['scenarios']for c in counts)==48379 and sum(c['records']for c in counts)==486484)")
s=change(s,'    buf=io.BytesIO()',"""    need(n==sum(c['included']for c in counts) and n<=48379)
    means['better_than_cv']={s:bool(float(v)<means['mean_ade_cv_mm']) for s,v in means['mean_ade_top1_mm'].items()}
    buf=io.BytesIO()""")
save('WT05',s)
out(D+'CHANGES.diff','\n'.join(diff)+'\n')
print(len(diff))
