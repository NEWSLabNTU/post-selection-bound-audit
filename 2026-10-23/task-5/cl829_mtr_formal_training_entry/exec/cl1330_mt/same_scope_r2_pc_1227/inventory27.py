"""Read-only geometry projection, before and independent of any gap computation."""
import os,sys,stat,re,json,math,hashlib
from pathlib import PurePosixPath
ROOT='/home/thsxw/mtr_womd_first_read_run1/root'
FILES=('admin/EXIT_joint_01.json','admin/JOINT_step_01.json',
       'joint/a01/MTR_F_EXIT.json','joint/a01/MTR_F_STATISTICS_PRIVATE.json')
SEEDS=[20261006,20261007,20261008]
REGISTERED=frozenset('CV E H H_over_E Hcomb Hcomb_over_E Hdel Hdelall R2 R2_above_09 W alignment_abstain_D alignment_abstain_U1 alignment_abstain_U1_minus_D alignment_abstain_U32 alignment_abstain_U32_minus_U1 alignment_abstain_Uall alignment_abstain_Uall_minus_U32 alignment_raw_D alignment_raw_U1 alignment_raw_U1_minus_D alignment_raw_U32 alignment_raw_U32_minus_U1 alignment_raw_Uall alignment_raw_Uall_minus_U32 boundary boundary_absolute col_only_rmse holdout_R2 holdout_unavailable holdout_undefined interaction_rms label_in_absolute label_in_absolute_matched label_in_distance label_in_distance_endpoint_difference label_in_distance_endpoint_hit label_in_distance_matched label_in_history_1 label_in_history_2 label_in_history_3 label_in_main label_in_matched label_in_permutation label_in_selected_rate label_in_swap_endpoint_hit label_in_swap_hit_difference label_in_type_CYCLIST label_in_type_PEDESTRIAN label_in_type_VEHICLE label_out_absolute label_out_absolute_matched label_out_deletion_endpoint_hit label_out_deletion_hit_difference label_out_distance label_out_distance_endpoint_difference label_out_distance_endpoint_hit label_out_distance_matched label_out_history_1 label_out_history_2 label_out_history_3 label_out_main label_out_matched label_out_permutation label_out_selected_rate label_out_swap_endpoint_hit label_out_swap_hit_difference label_out_type_CYCLIST label_out_type_PEDESTRIAN label_out_type_VEHICLE model_minus_CV order_absolute_mean order_max order_mean random_swap resampling row_only_rmse swap_best top_5pct_H_share'.split())
LINE='MTR-F'
RELEASE='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
MAIN='c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b'
def need(v,key):
    if not v:raise ValueError(key)
def sha(v):
    return hashlib.sha256(v).hexdigest()
def pin(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None
def number(v):
    return type(v) in (int,float) and math.isfinite(v)
def wire(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def unique(p):
    d=dict(p)
    need(len(d)==len(p),'duplicate')
    return d
def parse(b):
    def invalid(x):raise ValueError('numeric')
    return json.loads(b.decode('utf-8'),object_pairs_hook=unique,parse_constant=invalid)
def read_one(name):
    import pwd
    need(name in FILES and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.getuid()==os.geteuid(),'user')
    parts=PurePosixPath(ROOT,name).parts
    flags=os.O_CLOEXEC|os.O_NOFOLLOW|os.O_RDONLY
    fd=os.open('/',flags|os.O_DIRECTORY)
    try:
        for part in parts[1:-1]:
            nex=os.open(part,flags|os.O_DIRECTORY,dir_fd=fd)
            os.close(fd)
            fd=nex
            if part!='home':need(os.fstat(fd).st_uid==os.getuid(),'owner')
        def ident(st):
            need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid()
                 and 0<st.st_size<=16777216,'file')
            return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns
        def at():return ident(os.stat(parts[-1],dir_fd=fd,follow_symlinks=False))
        before=at()
        with os.fdopen(os.open(parts[-1],flags|os.O_NONBLOCK,dir_fd=fd),'rb',buffering=0) as f:
            need(ident(os.fstat(f.fileno()))==before,'pre')
            raw=f.read(before[2])
            need(len(raw)==before[2] and ident(os.fstat(f.fileno()))==before,'post')
        need(before==at(),'replaced')
        return raw
    finally:os.close(fd)

def projection(fetch,release,primary,n):
    need(pin(release) and pin(primary) and type(n) is int and n>4,'identity')
    seals=[]
    def get(i,want=None):
        need(i==len(seals),'sequence')
        raw=fetch(FILES[i])
        h=sha(raw)
        need(want is None or pin(want) and h==want,'pin')
        seals.append(h)
        return parse(raw)
    ended=get(0)
    need(type(ended['rc']) is int and ended['rc']==0 and pin(ended['out']) and pin(ended['err'])
         and ended['at'] and number(ended['seconds']) and ended['seconds']>=0,'exit')
    x=get(1)
    need(x['release']==release and x['folder']==ROOT+'/joint/a01' and type(x['status']) is int
         and x['status']==0 and x['acceptance']==2 and x['err']==''
         and x['out'].splitlines()[-1]=='COMPLETE, some values held back','joint')
    pins=x['pins']
    need(pins['primary']==primary and all(pin(pins[k]) for k in ('statistics','exit')),'main')
    controls={k:sha(wire(x[k])) for k in ('disclosures','order_control')}
    e=get(2,pins['exit'])
    need(e['line']==LINE and e['second_read_requested'] is False and e['passers']==SEEDS
         and e['status']==x['status'] and e['statistics_note']=='recorded'
         and all(e[k]==pins[k] for k in ('statistics','primary')),'custody')
    y=get(3,pins['statistics'])
    need(y['line']==LINE and y['seeds']==SEEDS and y['small_cells']=='n <= 4: n only'
         and set(y['gates'])==set(map(str,SEEDS)),'members')
    more=y['beside_the_tables']
    need(more['passers']==SEEDS,'passers')
    flags=[]
    for t in SEEDS:
        table=y['gates'][str(t)]
        need(set(table)==REGISTERED,'field-set')
        for v in table.values():
            if isinstance(v,dict) and type(v.get('n')) is int and v['n']<=4:
                need(set(v)=={'n'},'small')
        h=table['H']
        need(type(h) is dict and type(h.get('n')) is int,'H-form')
        r=table['resampling']
        need(isinstance(r,dict),'draw-schema')
        flags.append(dict(H_full_mean=h['n']==n and number(h.get('mean')),
                H_ci_pair=isinstance(h.get('ci95'),list) and len(h['ci95'])==2 and all(map(number,h['ci95'])),
                draw_prefix_identifiable=r.get('scenarios')==n and r.get('replicates')==2000
                    and pin(r.get('indices_sha256'))))
    pairs=more.get('certificate_pairs') or {}
    need(set(more)<=set(('passers','threshold','item_12a','native_top1','certificate_received',
                          'certificate_failed','certificate_pairs')),'side-schema')
    return dict(scope='joint/a01-summary-schema-only',seals=seals,controls=controls,
                H_full_means=all(f['H_full_mean'] for f in flags),
                H_ci_pairs=all(f['H_ci_pair'] for f in flags),
                resampling_prefix_metadata=all(f['draw_prefix_identifiable'] for f in flags),
                registered_names_exact=True,certificate_four_only=set(pairs.get('joint',{}))=={'W1','W2','W3','W4'},
                direct_S_CG='not_identified_in_registered_fields',
                own='not_established',simultaneous='not_identified',held_preserved=True)
