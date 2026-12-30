eval(load("pref"))(2418,['rights_k.py','records/rights_k.txt','port_k.py','records/port_k.txt']);let r=load('ref');r[2422]=[load("A_k")+"records/owner_and_status_28k.json","4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb"];store('ref',r);text(load("raw_lineage_j.txt").split('\n').filter(s=>/^1611 (39|4[08]|49|50)/.test(s)));text(load('raw_port_k.txt').split('\n').filter(s=>/^1626 [1-4]\d /.test(s)))
await eval(load("add"))("scope_k_e1.py",eval(load("lib"))()+String.raw`
import re,json
source=json.loads('\n'.join(raw(2422)))
# Only the owner's current instruction, no other session contents.
def collect(v,d):
    if isinstance(v,dict):
        for k,item in v.items():
            yield from collect(item,d+[str(k)])
    elif isinstance(v,list):
        for item in v:yield from collect(item,d+['*'])
    elif type(v) is str and re.search('实跑|接到|实做|真正跑|开始跑|实质|真正开始|工程|实际|开工|没做|任务|实验|没跑|在跑',v) and len(v)<1200:
        yield d,v
print('owner metadata',type(source).__name__)
for path,s in collect(source,[]):
    if not any(re.search(r'(?i)owner|^user|^question|^instruction|^要求|^本人',x) for x in path):continue
    if any(re.search(r'(?i)other|status|agent|assistant|pre_|session',x) for x in path):continue
    if re.search(r'(?i)[\\/]|[0-9a-f]{16}|\d+\.\d+|\.json|私|受限|日志',s):continue
    print('owner directive',s[:350])
for n,seg in [(2406,[1,5,11,16]),(2408,[1,5,8,14]),(2410,[1,5,9,15,17,27]),(2412,[3,5,9,14,15]),(1900,[18,19,20,21])]:
    for i,s in enumerate(raw(n),1):
        if i not in seg or s.startswith('C'):continue
        t=re.sub(r'\S*(?:[\\/]|[a-f0-9]{8}|\.json|\.log|\.npy|\.txt|\.py|\.sh)\S*',' … ',s)
        print(n,i,' | '.join(w for w in re.split(r'[。，；]',t) if re.search(r'原岗|科研（11）|仅|许可|批准|授权|范围|负[责]|本人|三格|四表|本次|一次|首号|已收|不再|完成|上一|耗尽|后续|实发|原计算|仅限|另发|不得|禁止|交还|退出|本机|原口|新增|扩权|再发|重发|排重|准用|另单|另批|重新|公用|接续|其他|保留|Wayformer',w) and not re.search(r'[0-9]+\.[0-9]+|#\d+|[\x60]|敏感|密文|印记',w)))
for n,seg in [(1611,[(246,260),(291,310),(377,402),(481,505)]),(1624,[(115,149)]),(1620,[(44,49)])]:
    for j,s in enumerate(raw(n),1):
        if s.strip() and any(a<=j<=b for a,b in seg) and not re.search(r'(?i)private|sealed|restricted|[a-f0-9]{16}|[\\/](?:data|home|root|mnt|Users)[\\/]|\.pkl|\.npy|\.tsv|\.json|\.npz|\.csv|dense|truth',s):print(n,j,s)
print('RESULT: PASS')`)
