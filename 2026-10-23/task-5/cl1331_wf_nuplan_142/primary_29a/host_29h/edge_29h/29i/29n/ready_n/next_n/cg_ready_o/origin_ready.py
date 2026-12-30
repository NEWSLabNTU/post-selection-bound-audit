"""Administrative references only. Neither execute the old entry nor dereference any of its paths."""
import ast, csv, hashlib, io, json, re

SEEDS=(20261006,20261007,20261008)
ENGINE="7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"
PLAN="405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
ORDER="b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"
DECISION="39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"
ORIGIN="4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"
REVIEW="3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"
FROZEN_PAGE="7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861"
RUNTIME_TABLE="d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09"
FILES=('eval_windows.csv','windows_index.csv','index_oi.npy','hcv_m_o.npy','hcv_m_i.npy','x_o.npy','columns_v1_0.csv')
POLICY='canonical-ordinal-v1:zero18-only-if-no-R:context19-36:k31'
ARM='Wayformer.nuPlan.dev.CG(F0).v1'

class Stop(ValueError):
    pass
def need(condition,where):
    if not condition:
        raise Stop(where)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def canon(value):
    return (json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()
def is_sha(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None

def references(code,review):
    """Extract immutable names/values, never prior control material, from ordinary code."""
    need(type(code) is bytes and digest(code)==ORIGIN,'source identity')
    need(type(review) is bytes and digest(review)==REVIEW,'index identity')
    nodes=[n.value for n in ast.parse(code).body if isinstance(n,ast.Assign)
           and getattr(n.targets[0],'id',None)=='EXPECTED']
    need(len(nodes)==1,'source declaration')
    original=ast.literal_eval(nodes[0])
    history=list(csv.DictReader(io.StringIO(review.decode('utf-8-sig')),delimiter='\t'))
    need(tuple(original)==SEEDS and tuple(int(r['seed']) for r in history)==SEEDS,'seed index')
    catalog={}
    for i,seed in enumerate(SEEDS):
        b=original[seed]
        a=b['inputs']
        lab=b['labels']
        row=history[i]
        need(row['attempt']=='wf%d_a01'%seed and row['sign_sha256']==RUNTIME_TABLE and
             is_sha(row['binding_sha256']),'historical identity')
        need(b['system']==seed and a['split']=='dev' and b['mode']=='real' and lab['kind']=='real','scope')
        need(set(a['features_files'])==set(FILES) and
             a['eval_window_list_sha256']==a['features_files']['eval_windows.csv'],'members')
        m=a['ledger_model']
        need(m['checkpoint_sha256']==a['checkpoint_sha256'] and m['model']=='Wayformer' and
             m['epoch']==150 and m['precision']=='float32/highest' and m['deterministic'] is True,'model')
        common=dict(features=a['features_manifest_sha256'],folds=a['folds_csv_sha256'],
                    cache_index=a['cache_index_sha256'],eval_list=a['eval_window_list_sha256'],
                    dev_store=lab['h5_sha256'],group_map=lab['groups_sha256'])
        system=dict(checkpoint=a['checkpoint_sha256'],ledger_header=a['ledger_header_sha256'],
                    ledger_index=a['ledger_index_sha256'])
        need(all(is_sha(q) for q in (*common.values(),*system.values(),*a['features_files'].values())),'source pins')
        shared=dict(common=common,members=a['features_files'],fold_counts=b['expected_fold_counts'])
        if i:
            need(shared==catalog[SEEDS[0]]['shared'],'mixed generation')
            for sibling in catalog.values():
                need(all(system[k]!=sibling['system'][k] for k in system),'repeated system')
        catalog[seed]=dict(shared=shared,system=system,model=m,batch=a['ledger_batch_size'],
                           historical_index=row['binding_sha256'])
    return catalog

def basis(seed,src):
    """Opaque input commitment. No paths, unlocks, releases or inferred permissions."""
    return digest(canon(dict(seed=seed,source=src,format=POLICY,program=ENGINE,plan=PLAN,
                             owner=DECISION,scope=ORDER,page=FROZEN_PAGE)))
