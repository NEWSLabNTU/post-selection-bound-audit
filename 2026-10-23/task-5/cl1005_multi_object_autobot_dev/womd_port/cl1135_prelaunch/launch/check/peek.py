import json
r=json.load(open('fetched/reg/READINGS.json',encoding='utf-8'))
print(list(r)); print(json.dumps(r['endpoints'],ensure_ascii=False)[:200])
def f(x,p):
    if isinstance(x,dict):
        for k,v in x.items(): f(v,p+'/'+str(k))
    elif isinstance(x,(list,)):
        for i,v in enumerate(x): f(v,p+'/%d'%i)
    elif isinstance(x,float) and any(abs(x-t)<1e-6 for t in (1.9684818468219893,15.557701005212667,-0.06966713701596358,14.188779303774538,4.228584276755025,18.066718164573995)): print(p,x)
f(r,'R')
for s in ('20261006','20261007'): f(json.load(open('fetched/reg/SEED_AGGREGATES_%s.json'%s,encoding='utf-8')),s)
d=json.load(open('fetched/root/RESULTS_DESCRIPTIVE.json',encoding='utf-8')); print(list(d), d['child_failures'], d['child_command_used'])
