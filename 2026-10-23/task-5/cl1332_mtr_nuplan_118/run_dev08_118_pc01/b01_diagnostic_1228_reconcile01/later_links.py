# Separate binding after failed outer G01. Never writes a G01 review.
def g_parent(pin,active):
    root=wd('G01')
    d=root/'result'
    g_need(BOUND['source']['case']==wire('G01') and BOUND['source']['sources']==F_BUNDLE,'g_case')
    g_need(str(d/'ROWS.json')==BOUND['paths']['rows'],'g_directory')
    src=g_read(root/'source.json')
    end=g_read(root/'process.exit.json')
    rows=g_read(d/'ROWS.json')
    summary=g_read(d/'SUMMARY.json')
    g_need(g_link(BOUND,src,end,rows,summary,G_PARTS)==pin,'g_link')
    m=g_exact(summary,True)
    g_keys(m,'what worker_rc parts rows controls seconds program_sha256 rows_sha256 job_sha256 peak_reserved labels_read facts','g_manifest')
    g_need(outcome('G01',0,m,4)=='checked' and m['controls']==[] and
           m['program_sha256']==F_BUNDLE['neighbours28.py'] and m['job_sha256']==JOB_SHA,'g_manifest_identity')
    r=g_exact(rows,True)
    coverage(r,active)
    g_need(m['rows']==len(active) and list(map(g_rowkey,r))==sorted(active),'g_sequence')
    g_match(rows,m['rows_sha256'],'g_rows')
    return d,m,dict(rows=g_sha(rows),summary=g_sha(summary)),r

def f_source(parents):
    w=wd('F01')
    return dict(case=wire('F01'),sources=F_BUNDLE,parents=parents,
        cmd=[PY,'-B','-u',str(w/'neighbours28.py'),'forward','--program',str(PROGRAM),'--job',str(JOB),
             '--job-sha',JOB_SHA,'--orders',str(G/'B10_ORDERS.json'),'--orders-sha',ORDERS,'--helpers',str(w),
             '--out',str(w/'result'),'--workers','3','--limit','0','--geometry',str(wd('G01')/'result/ROWS.json')])

def f_identity(parents,src,end,summary,rows,active):
    g_keys(parents,'G01','f_parents')
    g_keys(parents['G01'],'proof rows summary','f_parent_fields')
    g_need(src==g_encode(f_source(parents)),'f_origin')
    done=g_exact(end)
    g_keys(done,'stage rc when','f_exit_fields')
    g_need(done['stage']=='F01' and type(done['when']) is float and type(done['rc']) is int and done['rc']==0,'f_exit')
    m=g_exact(summary,True)
    g_keys(m,'what worker_rc parts rows controls seconds program_sha256 rows_sha256 job_sha256 peak_reserved labels_read','f_manifest')
    g_need(outcome('F01',0,m,3)=='checked' and m['job_sha256']==JOB_SHA and
           m['program_sha256']==F_BUNDLE['neighbours28.py'] and m['rows']==len(active),'f_identity')
    g_need(g_encode(m['worker_rc'])==g_encode([0]*3) and len(m['peak_reserved'])==3,'f_workers')
    g_need([c['precision'] for c in m['controls']]==[32,64]*3,'f_control_sequence')
    for control in m['controls']:g_keys(control,'precision same wrong_m','f_control_fields')
    r=g_exact(rows,True)
    coverage(r,active)
    g_need(list(map(g_rowkey,r))==sorted(active),'f_sequence')
    g_match(rows,m['rows_sha256'],'f_rows')
    return m,r,dict(source_pin=g_sha(src),exit_pin=g_sha(end),order_pin=ORDERS)

def f_partitions(parts,plans,geom,m,rows):
    g_need(len(parts)==len(plans)==3,'f_parts')
    changed={g_rowkey(r) for r in geom if r['rows_changed']}
    merged=[]
    ctl=[]
    peaks=[]
    for part,seq in zip(parts,plans):
        g_keys(part,'controls rows flags peak_reserved','f_part_fields')
        keys_now=[g_rowkey(r) for r in part['rows']]
        g_need(len(keys_now)==len(set(keys_now)),'f_duplicate')
        g_need(keys_now==seq,'f_partition_sequence')
        for k,r in zip(keys_now,part['rows']):
            g_keys(r,'window q order 32'+(' 32f 64f' if k in changed else ''),'f_branches')
            for mode in ('32','32f','64f'):
                if mode in r:g_keys(r[mode],'max_m top1_same top1_max_m top1_mean_m kept_same kept_max_m prob','f_fields')
        peaks.append(part['peak_reserved'])
        ctl.extend(part['controls'])
        merged.extend(part['rows'])
    g_need(g_encode(peaks)==g_encode(m['peak_reserved']) and g_encode(ctl)==g_encode(m['controls']),'f_merged_controls')
    g_need(g_encode(sorted(merged,key=g_rowkey))==g_encode(rows),'f_merge')

def parent(stage,pin,active):
    root=wd(stage)
    need(root.is_dir() and not root.is_symlink(),'parent root')
    if stage=='G01':return g_parent(pin,active)
    need(stage in ('D01','F01'),'parent stage')
    x=g_exact(checked(root/'review.json',pin))
    allowed_parent(wire(stage),stage,x)
    end=g_read(root/'process.exit.json')
    done=g_exact(end)
    need(done['stage']==stage and type(done['rc']) is int and done['rc']==0,'parent exit')
    d=root/'result'
    rows=checked(d/'ROWS.json',x['rows'])
    summary=checked(d/'SUMMARY.json',x['summary'])
    need(x['workers']==3 and x['worker_rc']==[0]*3,'parent workers')
    if stage=='D01':
        coverage(json.loads(rows),active)
        m=json.loads(summary)
        need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'parent inputs')
        need(m['program_sha256']==D_PROGRAM and m['b10_detail_sha256']==DETAIL and
             outcome('D01',0,m,3)=='checked','precision parent')
    else:
        m,_,evidence=f_identity(x['parents'],g_read(root/'source.json'),end,summary,rows,active)
        match(x,**evidence)
    return d,m,x

def tied_parents(prior,parent_pins):
    geo=prior['G01'][2]
    f=prior['F01'][2]
    g_need(f['parents']=={'G01':dict(proof=parent_pins['G01'],rows=geo['rows'],summary=geo['summary'])},'f_lineage')
