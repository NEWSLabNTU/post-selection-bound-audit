import json,sys,re
from pathlib import Path
raw=Path(sys.argv[1]).read_text('utf-8')
z=json.loads(raw)
r=z['result'] if isinstance(z,dict) else z
if isinstance(r,str): r=json.loads(r)
for x in r:
    v=x['v'];t='# '+x['k']+'\n\n'+v['summary']+'\n\n## interfaces\n'
    for i in v['interfaces']: t+='- '+i['name']+': '+i['contract']+' ['+i['where']+']\n'
    t+='\n## gaps\n'+''.join('- '+g+'\n' for g in v['gaps'])+'\n## reuse\n'+''.join('- '+u['file']+' | '+u['what']+' | as_is '+str(u['as_is'])+'\n' for u in v['reuse'])
    p=Path(sys.argv[2])/('map_'+x['k']+'.md');p.write_text(t,'utf-8');print(p.name,len(t))
