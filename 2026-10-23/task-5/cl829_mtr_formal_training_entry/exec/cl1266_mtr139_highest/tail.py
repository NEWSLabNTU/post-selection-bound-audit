draw=load(D/'draw.json')
pins=draw[s]['pins']
adapter,ident,entry_code=build()
require(ident==hdr['model'] and entry_code==identities[0]['training_entry'],'production model')
def settings():
    return [T.get_float32_matmul_precision(),T.backends.cuda.matmul.allow_tf32,T.backends.cudnn.allow_tf32,T.are_deterministic_algorithms_enabled(),T.backends.cudnn.benchmark]
original=settings()
require(original[:2]==['medium',True] and original[3:]==[True,False] and os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1','original precision')
highest=['highest',False,False,True,False]
say('READY',seed=s,model=ident,original=original)
fields=('traj','probs','top1','kept_ids')
def forward(mode,sz):
    if mode=='highest':
        T.backends.cuda.matmul.allow_tf32=False
        T.backends.cudnn.allow_tf32=False
        T.set_float32_matmul_precision('highest')
        expected=highest
    else:
        T.backends.cudnn.allow_tf32=original[2]
        T.set_float32_matmul_precision('medium')
        expected=original
    require(settings()==expected,'precision setup')
    say('LAYOUT',seed=s,k=k,batch=sz,settings=settings(),actions=n)
    parts=[]
    elapsed=0
    for start in range(0,n,sz):
        keys=acts[start:start+sz]
        x=b.editor.build_actions(S,C,keys)
        if mode=='highest':
            for i,key in enumerate(keys):
                j=start+i
                require(b.editor.tensor_digest(x,i)==meta['tensor_sha256'][j],('tensor',j))
                require(b.editor.check_identity(m['slot_ids'],key[0],key[1],m['cand_ids'],key[2],m['target_id'])==meta['post_ids'][j],('post',j))
        T.cuda.synchronize()
        t=time.perf_counter_ns()
        y=adapter.forward(x,arrays,m)
        T.cuda.synchronize()
        elapsed+=time.perf_counter_ns()-t
        require(settings()==expected,'precision changed')
        if mode=='medium':
            for f in fields:require(eq(y[f],gold[sz][f][start:start+len(keys)]),(k,start,sz,f))
        else:parts.append({f:y[f].copy() for f in fields})
    say('TIMED',seed=s,k=k,batch=sz,mode=mode,ns=elapsed,n=n)
    timings[mode+str(sz)]=elapsed
    if parts:return {f:np.concatenate([z[f] for z in parts]) for f in fields}
def compare(a,b):
    dc=np.abs(a['traj'].astype(np.float64)-b['traj'].astype(np.float64)).reshape(n,-1).max(1)
    kept=(a['kept_ids']!=b['kept_ids']).any(1)
    change=a['top1']!=b['top1']
    def detail(j):
        def top(z):
            q=np.sort(z['probs'][j].astype(np.float64))
            return [int(z['top1'][j]),float(q[-1]-q[-2])]
        return [int(j),float(dc[j]),top(a),top(b),bool(kept[j])]
    return dict(peak=detail(dc.argmax()),over100=int((dc>1e-4).sum()),over1000=int((dc>1e-3).sum()),flips=[detail(j) for j in np.flatnonzero(change)],kept=int(kept.sum()),target=detail(case[1]) if case else None)
for key,(count,hf,hc) in pins.items():
    k=int(key)
    item=manifest['windows'][k]
    m,arrays,digest,_=b.load_window(inputs,item)
    acts=list(b.editor.enumerate_actions(m['slot_ids'],m['cand_ids']))
    n=len(acts)
    require(n==int(count) and k<(5858 if s=='07' else 3645),'frame')
    case=next((r for r in draw['fixed'][s] if r[0]==k),None)
    if case:require(case[2]==m['window_id'] and list(acts[case[1]])==case[3:6],'fixed')
    S,C=({f:arrays[p+f] for f in b.AGENT_FIELDS} for p in ('s0_','cand_'))
    gold={};timings={};metas=[]
    for h,r,sz,pin in zip(('formal','certificate'),records,(128,1),(hf,hc)):
        require(r[k]['sha256']==pin,'shard')
        meta,pred=get_prediction(k,h,r[k])
        require(digest==meta['input_sha256']==item['sha256'] and meta['window_id']==m['window_id'] and meta['n_actions']==n,'input')
        require(all(tuple(int(pred[w][j]) for w in ('a_type','o_slot','i_index'))==tuple(a) for j,a in enumerate(acts)),'keys')
        gold[sz]=pred
        metas.append(meta)
    for f in ('tensor_sha256','post_ids'):require(metas[0][f]==metas[1][f],f)
    F=forward('highest',128)
    H=forward('highest',1)
    for z in (F,H):
        require(z['traj'].shape==(n,64,30,2) and z['probs'].shape==(n,64) and z['kept_ids'].shape==(n,6) and np.isfinite(z['traj']).all() and np.isfinite(z['probs']).all() and np.array_equal(z['probs'].argmax(1),z['top1']),'outputs')
    comparisons={name:compare(x,y) for name,x,y in [('FC',F,H),('FF',F,gold[128]),('CC',H,gold[1])]}
    say('COMPARED',seed=s,k=k,window=m['window_id'],n=n,groups=['fixed' if case else 'random'],results=comparisons)
    forward('medium',128)
    forward('medium',1)
    say('DONE',seed=s,k=k,n=n,times=timings)
say('FINISHED',seed=s)
