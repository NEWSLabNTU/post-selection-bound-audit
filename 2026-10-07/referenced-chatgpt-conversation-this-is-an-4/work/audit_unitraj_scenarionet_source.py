"""Read-only official source snapshots; never imports downloaded modules."""
import concurrent.futures,datetime,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'outputs/unitraj_source_review_v1'
REPOS={
 'scenarionet':('metadriverse/scenarionet',['scenarionet/converter/nuplan/type.py','scenarionet/converter/nuplan/utils.py']),
 'unitraj':('vita-epfl/UniTraj',['unitraj/datasets/base_dataset.py','unitraj/datasets/types.py','unitraj/models/base_model/base_model.py','unitraj/configs/method/wayformer.yaml','unitraj/configs/method/autobot.yaml','unitraj/configs/method/MTR.yaml'])}
def fetch(url):
 r=urllib.request.Request(url,headers={'User-Agent':'research-source-audit','Accept':'application/vnd.github+json' if 'api.github.com' in url else 'text/plain'})
 with urllib.request.urlopen(r,timeout=45) as f:return f.read()
def repo_job(item):
 name,(repo,files)=item;d=json.loads(fetch('https://api.github.com/repos/'+repo+'/commits/main'));commit=d['sha'];rows=[]
 for rel in files:
  raw='https://raw.githubusercontent.com/'+repo+'/'+commit+'/'+rel;b=fetch(raw);p=ROOT/name/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
  rows.append(dict(path=rel,sha256=hashlib.sha256(b).hexdigest(),url='https://github.com/'+repo+'/blob/'+commit+'/'+rel,local=str(p.resolve())))
 return name,dict(repo=repo,commit=commit,files=rows)
def main():
 ROOT.mkdir(parents=True,exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:rows=dict(e.map(repo_job,REPOS.items()))
 out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),repos=rows,official_source_only=True,converter_executed=False,UniTraj_executed=False,server_experiment_modified=False)
 (ROOT/'SOURCE_MANIFEST.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 for name,r in rows.items():print(name,r['commit'],'files',len(r['files']))
 print('No converted data or model execution')
if __name__=='__main__':main()
