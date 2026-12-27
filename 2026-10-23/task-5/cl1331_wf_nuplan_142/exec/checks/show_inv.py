import json,sys
b=json.load(open(sys.argv[1],encoding='utf-8-sig'))
c=b['142']; print('142',json.dumps(c,indent=1)[:5000])
d=b['241']
for k,v in d.items():
    s=json.dumps(v); print('241',k,s[:420])
