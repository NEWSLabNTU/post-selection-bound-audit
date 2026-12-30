from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve()
print('script pre',sys.argv[1],'actual',hashlib.sha256(here.read_bytes()).hexdigest())
for name in ['check2.py','records/check2.txt']:
    data=(here.parent/name).read_bytes()
    print(name,hashlib.sha256(data).hexdigest())
    for n,t in enumerate(data.decode('utf-8-sig').splitlines(),1):
        if 'iter(packets)' in t or 'next(read,' in t or 'TypeError:' in t or '4 returned' in t:
            print(n,t)
packets=[b'fixture']
it=iter(packets)
read=it.__next__
print('it',type(it),'has __next__',hasattr(it,'__next__'))
print('read',type(read),'has __next__',hasattr(read,'__next__'),'callable',callable(read))
print('script after',hashlib.sha256(here.read_bytes()).hexdigest())
