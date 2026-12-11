"""Use an immutable official CPU wheel to avoid downloading unused CUDA libraries."""
from pathlib import Path
import urllib.request,urllib.parse,json
from html.parser import HTMLParser
root=Path(__file__).absolute().parent
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        if tag=='a':self.links.append(dict(attrs).get('href',''))
with urllib.request.urlopen('https://download.pytorch.org/whl/cpu/torch/',timeout=60) as r:text=r.read().decode()
p=Links();p.feed(text);urls=[u for u in p.links if 'torch-2.7.1%2Bcpu-cp310-cp310-manylinux_2_28_x86_64.whl' in u]
assert len(urls)==1;url=urllib.parse.urljoin('https://download.pytorch.org/whl/cpu/torch/',urls[0]);file,frag=url.split('#');h=urllib.parse.parse_qs(frag)['sha256'][0]
plan=json.loads((root/'download_plan.json').read_text())
if not (root/'download_plan_GPU_unused.json').exists():(root/'download_plan_GPU_unused.json').write_text(json.dumps(plan,indent=2))
plan['install']=[x for x in plan['install'] if not x['metadata']['name'].startswith('nvidia-') and x['metadata']['name']!='triton']
for x in plan['install']:
    if x['metadata']['name']=='torch':x['download_info']=dict(url=file,archive_info={'hashes':{'sha256':h}})
(root/'download_plan.json').write_text(json.dumps(plan,indent=2));print('SERVER_CPU_PLAN_READY',len(plan['install']),flush=True)
