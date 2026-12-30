"""J01 only. Loaded after the linked template's extraction of the common validators."""
import math

def strict_file(path,pin):
    return g_match(g_read(path),pin,'file_digest')

def exit28(raw,tag,rc):
    done=g_exact(raw)
    g_keys(done,'stage rc when','exit_keys')
    a,b=INTERVAL[tag]
    need(done['stage']==tag and type(done['rc']) is int and done['rc']==rc and
         type(done['when']) is float and a<=done['when']<=b,'process_exit_'+tag)

def three(x):
    return type(x['workers']) is int and x['workers']==3 and g_encode(x['worker_rc'])==g_encode([0,0,0])

def d_parent(pin,active):
    root=wd('D01')
    need(pin==PRECISION['proof'] and PRECISION['rc']==3 and PRECISION['python']==PY,'specific_precision')
    x=g_exact(strict_file(root/'review.json',pin))
    need(three(x) and x['stage']=='D01' and x['parents']=={} and type(x['rc']) is int and
         x['rc']==3 and x['state']=='criteria_stop','precision_review')
    need(g_encode(x['case'])==g_encode(PRECISION['case'])==g_encode(wire('D01')),'precision_case')
    exit28(g_read(root/'process.exit.json'),'D01',3)
    d=root/'result'
    summary=strict_file(d/'SUMMARY.json',x['summary'])
    m=g_exact(summary,True)
    need(m['gate']=='B10_CAUSE' and m['program_sha256']==D_PROGRAM==PRECISION['program'] and
         m['b10_detail_sha256']==DETAIL==PRECISION['detail'] and m['job_sha256']==JOB_SHA and
         m['orders_sha256']==ORDERS and three(m) and type(m['parts']) is int and m['parts']==3,
         'precision_inputs')
    need(outcome('D01',3,m,3)=='criteria_stop' and g_encode(m['rules'])==g_encode(D_RULES) and
         D_RULES=={'D1':True,'D2':False,'D3':False,'D4':True},'precision_rules')
    need(m['facts']['orders']==len(active) and m['facts']['controls']==100,'precision_support')
    rows=strict_file(d/'ROWS.json',x['rows'])
    r=g_exact(rows,True)
    coverage(r,active)
    return d,m,x,r,rows,summary

def f_parent(pin,active):
    root=wd('F01')
    x=g_exact(strict_file(root/'review.json',pin))
    allowed_parent(wire('F01'),'F01',x)
    need(type(x['rc']) is int and three(x),'forward_review')
    end=g_read(root/'process.exit.json')
    exit28(end,'F01',0)
    d=root/'result'
    rows=strict_file(d/'ROWS.json',x['rows'])
    summary=strict_file(d/'SUMMARY.json',x['summary'])
    m,r,evidence=f_identity(x['parents'],g_read(root/'source.json'),end,summary,rows,active)
    match(x,**evidence)
    return d,m,x,r,rows,summary

def number(v):
    return type(v) in (int,float) and math.isfinite(v) and v>=0

def support28(prior,active,pins):
    tied_parents(prior,pins)
    f=prior['F01']
    need(f[2]['parents']['G01']['proof']==pins['G01'],'wrong_geometry')
    controls=f[1]['controls']
    need(type(controls) is list and len(controls)==6,'controls')
    for c in controls:
        need(type(c['precision']) is int and type(c['same']) is bool and number(c['wrong_m']),'control_types')
    for k in ('G01','F01','D01'):
        p=prior[k]
        need(type(p[3]) is list and len(p[3])==len(active),'count')
        need(g_sha(p[4])==p[2]['rows'] and g_sha(p[5])==p[2]['summary'],'parent_buffers')
    for geom,forward in zip(prior['G01'][3],f[3]):
        need(g_rowkey(geom)==g_rowkey(forward),'paired')
        need(all(type(geom[k]) is int and geom[k]>=0 for k in ('rows_changed','rows_tied')),'geometry_fields')
        modes=('32','32f','64f') if geom['rows_changed'] else ('32',)
        g_keys(forward,'window q order '+' '.join(modes),'f_branches')
        for name in modes:
            mode=forward[name]
            g_keys(mode,'max_m top1_same top1_max_m top1_mean_m kept_same kept_max_m prob','f_fields')
            need(type(mode['top1_same']) is bool and type(mode['kept_same']) is bool and
                 all(number(mode[k]) for k in ('max_m','top1_max_m','top1_mean_m','kept_max_m','prob')),'f_values')
    for row in prior['D01'][3]:
        g_rowkey(row)
        need(number(row['gap64_m']) and type(row['top1_same64']) is bool and type(row['kept_same64']) is bool,
             'precision_values')

def packet(gate,code,prior,parents):
    # The ordered hashes are from the receipts, not computed from the outbound stream.
    pins=[GATE,F_BUNDLE['neighbours28.py'],parents['G01']['rows'],parents['F01']['rows'],
          parents['D01']['rows'],parents['F01']['summary']]
    blocks=[gate,code,prior['G01'][4],prior['F01'][4],prior['D01'][4],prior['F01'][5]]
    need([g_sha(b) for b in blocks]==pins,'consumed_bytes')
    return g_encode(pins)+b''.join(len(b).to_bytes(8,'big')+b for b in blocks)

def collect28(w,parents,rc,prog,active):
    raw=g_read(w/'judgment.json')
    m=g_exact(raw,True)
    g_keys(m,'gate facts status rules program_sha256 labels_read cause_sha256 geometry_sha256 forward_sha256','judgment_fields')
    state=outcome('J01',rc,m,0)
    need(m['gate']=='B10_NEIGHBOURS' and m['program_sha256']==prog and m['facts']['orders']==len(active),'judge_identity')
    for tag,key in [('D01','cause'),('G01','geometry'),('F01','forward')]:
        need(m[key+'_sha256']==parents[tag]['rows'],'J inputs')
    return dict(stage='J01',case=wire('J01'),state=state,rc=rc,parents=parents,summary=g_sha(raw),rules=m['rules'])

def execute(stage,workers,required,owed,sources,parent_pins):
    need(stage=='J01' and workers==0 and parent_pins==EXACT and set(parent_pins)=={'D01','G01','F01'},'single_case')
    need(required==[0,2147483648,40000000000,500000000000] and owed==[0]*4,'plan')
    w=wd(stage)
    need(not os.path.lexists(w) and P.resolve(strict=True)==P,'unused')
    readings=survey(False)
    emit('PLAN',stage=stage,workers=workers,required=required,owed=owed)
    budget(*readings,required,owed)
    gate=strict_file(G/'gate_evidence_mtr.py',GATE)
    spec=json.loads(strict_file(G/'B10_ORDERS.json',ORDERS))['production']
    all_keys,active=keys(spec)
    need(len(active)==len(all_keys)==12800,'original informative coverage')
    for role in parent_pins:
        root=wd(role)
        need(root.is_dir() and not root.is_symlink(),'parent root')
    prior=dict(D01=d_parent(parent_pins['D01'],active),G01=g_parent(parent_pins['G01'],active),
               F01=f_parent(parent_pins['F01'],active))
    support28(prior,active,parent_pins)
    parents={s:dict(proof=parent_pins[s],rows=v[2]['rows'],summary=v[2]['summary']) for s,v in prior.items()}
    name='neighbours28.py'
    need(list(sources)==[name],'only_judge')
    body,prog=sources[name]
    code=body.encode('utf-8')
    need(g_sha(code)==prog==F_BUNDLE[name],'judge_code')
    payload=packet(gate,code,prior,parents)
    cmd=[PY,'-IB','-u','-c',BRIDGE]
    w.mkdir(mode=0o700)
    need(put(w/'gate_evidence_mtr.py',gate)==GATE and put(w/name,code)==prog,'sources')
    record(w/'source.json',dict(case=wire(stage),sources={name:prog},parents=parents,cmd=cmd,
           stdin_sha256=g_sha(payload),bridge_sha256=g_sha(BRIDGE.encode())))
    emit('BEGIN',stage=stage)
    with (w/'stdout.local').open('xb') as out,(w/'stderr.local').open('xb') as err:
        rc=subprocess.run(cmd,env=environment(False),cwd=w,input=payload,stdout=out,stderr=err).returncode
    record(w/'process.exit.json',dict(stage=stage,rc=rc,when=time.time()))
    emit('PROCESS_EXIT',stage=stage,rc=rc)
    need(type(rc) is int and rc in (0,3),'process')
    result=collect28(w,parents,rc,prog,active)
    strict_file(wd('F01')/'result/SUMMARY.json',parents['F01']['summary'])
    proof=record(w/'review.json',result)
    emit('REVIEW',stage=stage,state=result['state'],proof=proof,rc=rc,workers=workers,rules=result['rules'])
    return rc
