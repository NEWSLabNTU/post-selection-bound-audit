"""Assemble review documents by an explicit list after verifying all local sources.
No publication, sharing, credentials, production launch, user authorisation or remote actions.
"""
from verify import *
def package(tag):
    reports=run(tag)
    order=[]
    def add(name):
        assert name and name not in order and '\\' not in name and (E/name).resolve().is_relative_to(E)
        order.append(name)
    for r in reports[:0:-1]:
        add(r[0]);add((Path(r[0]).parent/r[2]).as_posix())
    for n in 'PENDING_CL1302.tsv RULINGS_CL1302.tsv ENV_CL1302.tsv TALLY.tsv SOURCES_CL1302.tsv mtr/HANDLING.tsv'.split():add(n)
    for k in ('V85','V86'):
        for r in tsv(identify(k)):
            if r['member'] not in order:add(r['member'])
        add(identify(k).relative_to(E).as_posix())
    for n in 'BINDINGS.tsv ENDS.tsv K6.tsv NEED.tsv QUOTED.tsv SEARCH.tsv history.py quote.py reader.diff reader.py reader/FLOW.tsv reader/k6_audit.py reader/main_candidate_r2.py'.split():add('womd/'+n)
    for n in 'BRANCHES.tsv CALLS.tsv CHANGES.diff FILES.tsv MODULES.tsv REQUIREMENTS.tsv STATIC.tsv derive.py r3/host142/apply_session.py r3/host142/phase.py r3/apply/bridge.py'.split():add('wf142/'+n)
    for n in 'base.py compile.py verify.py package.py checked.tsv stage.py'.split():add('work/'+n)
    for item in accepted+[tag]:
        for suffix in ('.in','.refs'):add('work/'+item+suffix)
    local=['OWNER_CL1302.txt','site/realbind.local.diff','site/b/cl449/realbind.py','womd/reader/r9_input.py']
    local.extend('wf142/r3/'+r['file'] for r in tsv(identify('Z03')) if r['delta']=='identical')
    local.extend(['CL1302_AUTO_20261215.zip','CL1302_SITE_20261215.zip'])
    assert not set(order).intersection(local)
    def purpose(n):
        p=Path(n)
        if n=='OWNER_CL1302.txt':return 'original instruction, local only'
        if n=='RULINGS_CL1302.tsv':return 'owner rulings in force, scope limited'
        if n=='PENDING_CL1302.tsv':return 'only two present decisions'
        if n.startswith('work/'):return 'documentary method, requires retained local tree'
        if p.suffix=='.zip':return 'already delivered, verified separately'
        if p.name.startswith('CLAIMS_'):return 'adjacent receipt, not execution authority'
        if p.suffix=='.md':
            if p.name.startswith('SIGN_'):return 'present decision draft, unsigned'
            if p.name.startswith('FORM_'):return 'review request, not ready for launch signature'
            return 'current review, no operation'
        if p.suffix in {'.py','.sh','.diff'}:return 'offline draft or derivation, no launch'
        return 'supporting table or draft manifest'
    idx='INDEX_CL1302.tsv'
    rows=[('role','distribution','member','absolute_path','bytes','sha256')]
    for n in order+local:
        p=E/n
        assert p.is_file() and not p.is_symlink() and not p.name.endswith('nowfill')
        if p.suffix in ('.py','.sh','.diff','.in','.tsv','.md','.txt','.refs') and n in order:
            s=p.read_text(encoding='utf8')
            assert not re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY|(?:sk-|xoxb-)[A-Za-z0-9_-]{32,}|(?:AKIA|ASIA)[A-Z0-9]{16}',s),n
        rows.append((purpose(n),'archive' if n in order else 'local anchor or separate archive',n,str(p),p.stat().st_size,sha(p)))
    assert not any(n in order for n in ('site/CODE43.tsv','site/realbind.local.diff','OWNER_CL1302.txt'))
    for k in declined:
        p=E/lines(E/'work'/(k+'.in'))[0]
        assert all(v.relative_to(E).as_posix() not in order for v in (p,receipt(p,False)))
    table(idx,rows)
    order.append(idx)
    archive='CL1302_KEYAN10_REVIEW_20261215.zip'
    with zipfile.ZipFile(E/archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for n in order:z.write(E/n,n)
    with zipfile.ZipFile(E/archive) as z:
        assert not z.testzip() and z.namelist()==order
        for n in order:assert z.read(n)==(E/n).read_bytes()
    for r in tsv(E/idx):
        p=E/r['member'];assert p==Path(r['absolute_path']) and r['sha256']==sha(p) and p.stat().st_size==int(r['bytes'])
    print('archive files including index',len(order),'outside zip',len(local))
    publish=[archive,idx,reports[-1][0],reports[-1][2],'PENDING_CL1302.tsv','RULINGS_CL1302.tsv']
    listing='CHECKSUMS_CL1302.sha256'
    put(listing,''.join(sha(E/n)+'  '+n+'\n' for n in publish+local[-2:]))
    return [[n,sha(E/n),(E/n).stat().st_size] for n in publish+[listing]]
if __name__=='__main__':print(json.dumps(package(sys.argv[1])))
