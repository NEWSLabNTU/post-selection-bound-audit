import json,sys
d=json.loads(open(sys.argv[1],'rb').read())
for k,v in d.items():
    s=json.dumps(v,ensure_ascii=False)
    print(k,':',s[:420])
