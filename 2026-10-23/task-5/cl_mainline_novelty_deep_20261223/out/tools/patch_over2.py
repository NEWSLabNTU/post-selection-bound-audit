import json,io
p='records/main/level_override.json'; o=json.load(io.open(p,encoding='utf-8'))
o['zhang2013dds']='none'
io.open(p,'w',encoding='utf-8',newline='\n').write(json.dumps(o,indent=0))
