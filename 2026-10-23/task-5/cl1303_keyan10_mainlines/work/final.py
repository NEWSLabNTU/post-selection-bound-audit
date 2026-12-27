from context3 import *
import zipfile
def package():
    def confirm(names):
        assert len(set(names))==len(names)
        for n in names:
            p=F/n
            assert p.is_file() and p.resolve().is_relative_to(F)
            assert p.name==Path(n).name and all(x not in n.lower() for x in ['.nowfill','internal_handover','custody_local_only','owner_cl1303','ledger.txt','memo.md','report_site.','report_table.'])
            if p.suffix=='.md':
                cp=p.with_name('CLAIMS_'+p.stem+'.txt')
                assert cp.relative_to(F).as_posix() in names
                a=lines(cp)
                assert a[-1]=='RESULT: PASS' and a[1].endswith(sha(p))
                assert all(l.endswith(' | MATCH') for l in a if re.match(r'^C\d+ sha ',l))
            elif p.suffix=='.py':
                ast.parse(p.read_text('utf8'))
            elif p.suffix=='.tsv':
                with p.open(encoding='utf-8-sig',newline='') as f:
                    r=csv.reader(f,delimiter='\t');sz=len(next(r))
                    assert all(len(l)==sz for l in r),p
    main="SUMMARY_CL1303.md"
    assert sha(F/main)=='a2d4f5b127a5a6063ceeb2b24fc033fdf4cfc5014b290be01c2bed2c7f3fa1c0'
    names=[main,"CLAIMS_SUMMARY_CL1303.txt","PENDING_CL1303.tsv","CANDIDATE_CL1303.tsv","RULINGS_CL1303.tsv","ENV_CL1303.tsv","SOURCES_CL1303.tsv","TALLY.tsv","mtr/ACCEPT.tsv","mtr/REFERENCE.tsv","service/RESPONSES.tsv","work/RECHECK.tsv"]
    indexes=sorted(F.glob('*/INDEX_*.tsv'))
    assert len(indexes)==5
    for p in indexes:
        names.append(p.relative_to(F).as_posix())
        stage=[]
        for r in readtsv(p):
            n=r['file']
            assert (F/n)==Path(r['absolute_path']) and sha(F/n)==r['sha256'] and (F/n).stat().st_size==int(r['bytes'])
            stage.append(n)
            if n not in names:names.append(n)
            else:assert n=='RULINGS_CL1303.tsv'
        stage.append(p.relative_to(F).as_posix())
        zfile,=F.glob('CL1303_'+p.stem[6:]+'_*.zip')
        with zipfile.ZipFile(zfile) as z:
            assert z.namelist()==stage and z.testzip() is None
            assert all(z.read(f)==(F/f).read_bytes() for f in stage)
    confirm(names)
    def role(n):
        if n.endswith('.md'):return '有效报告，准备与审阅'
        if n.endswith('.diff') or n.endswith('.py'):return '独立稿或生成工具，不能用作真实入口'
        if 'CLAIMS_' in n:return '相邻回执'
        if 'INDEX_' in n:return '分包索引'
        if n.endswith('CUSTODY.txt'):return '外部登记候选，未提交'
        if n.startswith('PENDING') or 'RESPONSES' in n:return '待负责人提供或决定'
        if n.startswith('RULINGS'):return '既有原话与范围'
        return '证据、准备或核查表'
    def entry(n):return [n,sha(F/n),(F/n).stat().st_size]
    index='INDEX_CL1303.tsv'
    tab(index,[('member','absolute_path','bytes','sha256','用途')]+[(m,str(F/m),(F/m).stat().st_size,sha(F/m),role(m)) for m in names])
    names.append(index)
    checks='CHECKSUMS_CL1303.sha256'
    out(checks,''.join(sha(F/n)+'  '+n+'\n' for n in names))
    names.append(checks)
    pack='CL1303_KEYAN10_REVIEW_20261216.zip'
    with zipfile.ZipFile(F/pack,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for m in names:z.write(F/m,m)
    with zipfile.ZipFile(F/pack) as z:
        assert z.testzip() is None and z.namelist()==names
        for m in names:assert z.read(m)==(F/m).read_bytes()
    print('zip',len(names),'members. Active reports, stages, pins and disk bytes matched.')
    return [entry(m) for m in [pack,main,index,checks,'PENDING_CL1303.tsv','CLAIMS_SUMMARY_CL1303.txt']]
