import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
t=''.join(x.get('text','') for x in d)
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(t)
print(len(t), t.count('\n'))
