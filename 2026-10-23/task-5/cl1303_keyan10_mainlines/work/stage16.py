from context3 import *
import zipfile
def stage(folder,name,include):
    members=['RULINGS_CL1303.tsv']+[folder+'/'+x for x in include.split()]
    idx=folder+'/INDEX_'+name+'.tsv'
    rows=[('file','absolute_path','bytes','sha256')]
    for m in members:
        p=F/m
        if p.suffix=='.md':
            c=lines(p.with_name('CLAIMS_'+p.stem+'.txt'))
            assert c[-1]=='RESULT: PASS' and c[1].endswith(sha(p))
        if p.suffix=='.py':ast.parse(p.read_text('utf8'))
        rows.append((m,str(p),p.stat().st_size,sha(p)))
    tab(idx,rows)
    members.append(idx)
    pack=F/('CL1303_'+name+'_20261216.zip')
    with zipfile.ZipFile(pack,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for m in members:z.write(F/m,m)
    with zipfile.ZipFile(pack) as z:
        assert z.testzip() is None and z.namelist()==members
        for m in members:assert z.read(m)==(F/m).read_bytes()
    print(json.dumps([[pack.name,sha(pack),pack.stat().st_size]]))
