from checkdoc24 import *
import base64
fullcheck(F)
original=T/'cl1324_hp_origin/handoff24/install_link24.sh'
assert h(original)=='355240ac8d91b8b7c7368b7c70cac66a591e048fbc0ed436842b72c43869cb07'
members={w/'operator24/schedule24/original24.py':'0379760996116e9553f28eda51748f8e61e8b555a3bbf360662b31e36bb03a24',
 P/'hp/wf_commit24.py':'c3e0d963e197b7bc3ec048b3f8543fbdd1581a79df63bbebeca823671822a4c5',
 T/'cl1324_hp_origin/parent24/coordinator24.py':'a3a72dc3d55d59aa03d27c10d158de9e40f88b3153e00b2443c6a0111a17d630'}
review='\n'.join(t(B/f) for f in ['rv54_24.txt','rv60_24.txt','rv63_24.txt','wf53_24.txt'])
assert all(h(f)==pin and pin in review for f,pin in members.items())
a=t(original)
a=a[a.index("set -eu"):a.index("ROOT = Path")]+"""ROOT = Path('/home/thsxw')
NAME = 'KEYAN10_CL1324_coord'
DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
RAW = """+repr({f.name:(pin,base64.b64encode(f.read_bytes()).decode()) for f,pin in members.items()})+"\n"+a[a.index('def need'):]
a=a[:a.index('    need(set(RAW)')]+"""    need(set(RAW)=={'original24.py','wf_commit24.py','coordinator24.py'})
"""+a[a.index('    files = {}'):]
a=a.replace('        private(root)','        need(os.fstat(root).st_uid==os.getuid() and not os.fstat(root).st_mode & 0o022)').replace('HP07 link HOLD','coordinator install HOLD').replace('HP07 COLD_CODE_ONLY','COORD COLD_CODE_ONLY').replace('HP_LINK_ONLY','COORD_ONLY')
f=P/'hp/install_coord24.sh'
with f.open('x',encoding='ascii',newline='\n') as stream:stream.write(a)
print(f,h(f))
