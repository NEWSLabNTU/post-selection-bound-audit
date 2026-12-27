from c11 import *
import ast
base=p(4).parent.parent
def check(folder):
 root=base/folder/'code'
 fn=root/'FILES.tsv'
 pins={}
 for row in t(fn).splitlines():
  d,name=row.split('\t')
  assert name not in pins and h(root/name)==d and root in (root/name).resolve().parents
  pins[name]=d
  if name.endswith('.py'):ast.parse(t(root/name))
 assert set(pins)=={f.relative_to(root).as_posix() for f in root.rglob('*') if f.is_file() and f!=fn}
 print(folder,h(fn),len(pins))
 return pins
if __name__=='__main__':
 old=check('cl1311_mt241_local')
 new=check(sys.argv[1])
 print('changed or added',sorted(s for s in new if new[s]!=old.get(s)))
 print('removed',sorted(set(old)-set(new)))
 a=base/sys.argv[1]/'code/EDITABLE241.tsv'
 found=set()
 for row in t(a).splitlines():
  d,name=row.split('\t')
  assert name not in found and name.endswith('.py') and '..' not in name.split('/')
  assert re.fullmatch('[0-9a-f]{64}',d) and name.startswith(('/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/','/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/'))
  found.add(name)
 print('unique dependencies',len(found),h(a))
 print('local inventory only, no imports or current remote files verified')
