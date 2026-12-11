from pathlib import Path
from tempfile import TemporaryDirectory
from check_s12_identity import check

with TemporaryDirectory() as tmp:
    base,prev,cur=[Path(tmp)/n for n in ('r2','previous','current')]
    for p in (base,prev,cur):
        p.mkdir()
    for p in (base,cur):
        for f in ('DONE.json','MANIFEST.json'):
            (p/f).write_bytes(b'{}')
    for p in (prev,cur):
        (p/'supp07_readings.json').write_bytes(b'{"value":0}')
    check(base,prev,cur)
    for f,new in [('MANIFEST.json',b'{} '),('supp07_readings.json',b'{"value":1}')]:
        path=cur/f
        old=path.read_bytes()
        path.write_bytes(new)
        try:
            check(base,prev,cur)
        except AssertionError:
            print('rejected',f,'as expected')
        else:
            raise ValueError('failed negative control '+f)
        path.write_bytes(old)
