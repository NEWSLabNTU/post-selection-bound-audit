from base import *
import zipfile
def stage(folder,files,reports):
    names=['RULINGS_CL1302.tsv']+[folder+'/'+n for n in files.split()]
    for n in reports.split():
        p=E/folder/n
        c=p.with_name('CLAIMS_'+p.stem+'.txt')
        assert lines(c)[1].endswith(sha(p)) and lines(c)[-1]=='RESULT: PASS'
        names.extend([folder+'/'+n,folder+'/'+c.name])
    for name in names:
        if name.endswith('.py'):ast.parse((E/name).read_text('utf8'))
    idx=folder+'/INDEX_'+folder.upper()+'_CL1302.tsv'
    table(idx,[('member','absolute_path','bytes','sha256')]+[(n,str(E/n),(E/n).stat().st_size,sha(E/n)) for n in names])
    names.append(idx)
    pack=E/('CL1302_'+folder.upper()+'_20261215.zip')
    with zipfile.ZipFile(pack,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for n in names:z.write(E/n,n)
    with zipfile.ZipFile(pack) as z:
        assert z.testzip() is None and z.namelist()==names
        for n in names:assert z.read(n)==(E/n).read_bytes()
    print(json.dumps([[pack.name,sha(pack),pack.stat().st_size]]))
