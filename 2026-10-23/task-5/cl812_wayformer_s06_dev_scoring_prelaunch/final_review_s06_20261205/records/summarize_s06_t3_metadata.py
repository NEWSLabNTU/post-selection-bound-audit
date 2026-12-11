from pathlib import Path
import json,hashlib,re
R=Path(r'D:\Codex\2026-10-23\task-5'); O=Path(__file__).parent
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p): return json.loads((R/p).read_text(encoding='utf-8-sig'))
b='cl788_wayformer_ledger_stage_b/records/s05_full_01/'
w=load(b+'WINDOW_COUNTS.json');s=load(b+'SPEED_WINDOWS.json');p=load(b+'INPUT_PREFLIGHT.json')
byid={x['id']:x for x in w};u=sorted((x for x in w if x['n_occ']<31),key=lambda x:x['window_id'])
out=[]
def log(x): out.append(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False))
log('Local metadata audit; no inference, input tensors, labels, or server invocation')
log({'expected_underfull':959,'observed_underfull':len(u),'expected_speed_windows':100,'observed_speed_windows':len(s),'expected_speed_delete_inputs':3100,'observed_speed_delete_inputs':sum(byid[x['id']]['n_occ'] for x in s),'underfull_empty_object_inputs':sum(x['n_occ']==0 for x in u),'speed_list_ranks':all(x['rank']==i for i,x in enumerate(s,1)),'all_speed_full31':all(byid[x['id']]['n_occ']==31 for x in s),'input_preflight_cache':p['cache_sha256'],'input_preflight_speed':p['speed_sha256']})
log({'underfull_first_window_id':u[0]['window_id'],'underfull_last_window_id':u[-1]['window_id'],'speed_first':s[0],'speed_last':s[-1]})
base='cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/'
c=load(base+'model_check.json');h=load(base+'formal_header.json');rs=c['results']
log({'model_check_fields':list(c),'model':c['model'],'cache_sha256':c['cache_sha256'],'speed_sha256':c['speed_sha256'],'status':c['status'],'windows':len(rs),'all_repeat_zeros':all(x['repeat']['max_xy_m']==0 and x['repeat']['max_probability']==0 and x['repeat']['same_top1'] for x in rs),'fixed_permutations':sum(len(x['permutations']) for x in rs),'permutation_failed':sum(not y['passed'] for x in rs for y in x['permutations']),'formal_header_model':h['model'],'formal_header_controls':h['controls_sha256'],'formal_header_batch_size':h['batch_size'],'formal_header_packing':h['packing']})
log('Original JSON files are existing producer receipts, not newly executed controls')
for line in (O/'OWN_CHAT_T3_HITS.jsonl').read_text(encoding='utf-8').splitlines():
    x=json.loads(line)
    # Display only pre-task text messages and command invocations, not huge tool responses.
    if x['timestamp'] and x['timestamp']>'2026-12-05T10:40:00': continue
    payload=x['payload']; t=payload.get('type')
    if t=='message':
        text='\n'.join(z.get('text','') for z in payload.get('content',[]) if isinstance(z,dict))
        if re.search(r'\bT3\b|cl143|changed[-_ ]batch|改批',text,re.I):log({'chat_row':x['row'],'timestamp':x['timestamp'],'role':payload.get('role'),'text':text[:3600]})
    elif t in {'function_call','custom_tool_call'}:
        log({'chat_row':x['row'],'timestamp':x['timestamp'],'tool':payload.get('name'),'arguments':str(payload.get('arguments',payload.get('input','')))[:1800]})
with (O/'METADATA_AND_CHAT_SUMMARY.txt').open('x',encoding='utf-8') as f:f.write('\n'.join(out)+'\n')
for x in out[:5]:print(x)
print('Remaining historical chat projections saved; rows',len(out)-5)
