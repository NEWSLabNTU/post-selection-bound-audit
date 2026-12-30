"""Only pre-cleared administrative/source evidence, synthetic attestations, no numeric payloads."""
from pathlib import Path
import contextlib, json, hashlib, traceback, sys, types
from dataclasses import replace

D = Path(__file__).resolve().parent
T = D.parents[1]
R = D / 'records' / 'r2'
A = T/'cl_mainline_coord_resume_20261226/takeover'
ORDER = 'OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228'
PIN = 'c71d8a408abdfc9a11cf230d0976acda51a8aa8bdeac33dacc629c1c1f92b47f'


def eq(test, actual, required):
    print(test,'observed',repr(actual),'expected',repr(required),flush=True)
    if actual != required:
        raise AssertionError(test)


def get(path, sha):
    b = path.read_bytes()
    eq(path.name,hashlib.sha256(b).hexdigest(),sha)
    return b.decode('utf8')


def check_admin():
    proof = get(A/('CLAIMS_'+ORDER+'.txt'),'1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4')
    h = '31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
    doc = get(A/(ORDER+'.md'),h)
    eq('dispatch after fill',proof.splitlines()[1],'draft sha256 after fill: '+h)
    eq('dispatch end',proof.splitlines()[-1],'RESULT: PASS')
    eq('line 17','关闭重选、另算配对带和一切逐窗分支' in doc.splitlines()[16],True)
    catalog = {tag:(T/path[3:],dig) for tag,_,path,dig in
               (line.split(' | ') for line in doc.splitlines() if ' | sha | ' in line)}
    keys = 'C13 C1800 C2003 C2591 C2592 C27 C2878 C3000 C3028 C3030 C3031 C3078 C3082'.split()
    docs = {k:get(*catalog[k]) for k in keys}
    eq('pre-cleared references',len(docs),13)
    for a,b in (('C2591','C2592'),('C3030','C3031')):
        eq(a+' receipt',docs[b].splitlines()[1],'draft sha256 after fill: '+catalog[a][1])
        eq(a+' gate',docs[b].splitlines()[-1],'RESULT: PASS')
    section = doc.splitlines()[16]
    eq('item 5 named set', [k for k in catalog if '['+k+']' in section],
       ['C2003','C2878','C3027','C3028','C3030','C3078','C3082'])
    print('UNOPENED C3027 not known to be a permitted pure development summary. No content, no hash.')
    owner = [x for x in json.loads(docs['C3082']) if x['source']['question'].startswith('5／7')]
    eq('one controlling answer',len(owner),1)
    eq('message',owner[0]['message'],'01a2b88a-2887-7920-ac37-74254b5a29b0')
    eq('item 5',owner[0]['source']['answer'],'只准查已有汇总')
    for name,lineno,needle in [('C2003',24,'未在已核汇总中确认该列'),
                               ('C2878',32,'不能据此断言实表无列'),
                               ('C3028',43,'max D'),('C3028',45,'同模态 H'),
                               ('C3028',55,'同模态上界'),('C3030',28,'不开表不算数不触留出')]:
        eq(name+' L'+str(lineno)+' '+needle,needle in docs[name].splitlines()[lineno-1],True)
    eq('C3078 wf142 prior scope','未访问列值或执行归约' in json.loads(docs['C3078'])['wf142']['text'],True)
    print('Basis roles C2003:scope C2878:source gap C3028:definition C3030:PC task C3078:status C3082:owner')
    print('Neither target has a verified holder, in-scope pure object and historical receipt in these references.')
    proposal=json.loads(get(D/'REQUEST5.json','e4a8546dfcb2eeab99c7489b928a04eeB10dd10e1214da2e89e63eaab77ed5cb'.lower()))
    eq('draft only',(proposal['request_authority'],proposal['operational_order'],proposal['objects']),(None,None,None))
    eq('exact allowlist',list(proposal['allowlist']),['B4_SAME_FIRST','B4_PAIRED_DIFFERENCE'])
    eq('owner limit',proposal['owner_limit'],owner[0]['source']['answer'])
    print('End real scope. No subject, table, process on host or value used.')


def synthetic():
    m=sys.modules['synthetic5']=types.ModuleType('synthetic5')
    exec(compile(get(D/'status5.py',PIN),'status5.py','exec'),m.__dict__)
    a,b='B4_SAME_FIRST','B4_PAIRED_DIFFERENCE'
    eq('only new status roles',m.FIELDS,(a,b))
    p=m.Pin(a,('Wayformer','nuPlan','development'),
        '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e',
        'maximum-over-original-first-preserving-replacements','original','toy-A','toy-r',
        'toy-v','toy-column-a','toy-support','toy-weight','toy-location')
    q=replace(p,field=b,meaning='replacement-vs-same-first-original-paired-vehicle-day-difference-band',
        direction='ordinary-minus-same',source_column='toy-column-b',original_pairing='toy-pair')
    P={a:p,b:q}
    V={a:m.Evidence(p,True,''),b:m.Evidence(q,True,'toy-pair')}
    params=dict(allowed=P, observed=V, holder='toy-A',purpose='existing-summary-only',
                authorized=True,pure=True,actual_exit=0,complete=True)
    both={a:'EXISTING_VERIFIED',b:'EXISTING_VERIFIED'}
    def good(name,expect,**changes):
        eq('SYNTHETIC '+name,m.compare(**(params|changes)),expect)
    good('two fields',both)
    good('only bound point',{a:both[a],b:'UNVERIFIED'},allowed={a:p},observed={a:V[a]})
    good('only bound band',{a:'UNVERIFIED',b:both[b]},allowed={b:q},observed={b:V[b]})
    good('missing in named summary',both|{b:'NOT_IN_NAMED_SUMMARY'},observed=V|{b:m.Evidence(q,False,'')})
    good('neither identified',{a:'UNVERIFIED',b:'UNVERIFIED'},allowed={},observed={})
    controls=[
        ('other domain','development',{'allowed':P|{a:replace(p,domain=('Wayformer','nuPlan','other'))}}),
        ('newer version','source',{'observed':V|{a:replace(V[a],source=replace(p,source_version='toy-new'))}}),
        ('contribution','definition',{'allowed':P|{a:replace(p,meaning='unchanged-winner-share')}}),
        ('extra column','columns',{'observed':V|{'EXTRA':V[a]}}),
        ('marginal band','definition',{'allowed':P|{b:replace(q,meaning='marginal-band')}}),
        ('no original direction','direction',{'allowed':P|{b:replace(q,direction='unknown')}}),
        ('other pair','pairing',{'observed':V|{b:replace(V[b],vehicle_day_pairing='toy-other')}}),
        ('wrong owner','custodian',{'holder':'toy-B'}),
        ('no right','access',{'authorized':False}),
        ('mixed','access',{'pure':False}),
        ('recompute','scope',{'purpose':'reselect'}),
        ('unknown exit','exit',{'actual_exit':None}),
        ('failed exit','exit',{'actual_exit':1}),
        ('incomplete','exit',{'complete':False})]
    for name,why,change in controls:
        try:
            m.compare(**(params|change))
        except m.Stop as e:
            result=str(e)
        else:
            result='not refused'
        eq('SYNTHETIC '+name,result,why)
    print('PASS synthetic admin statuses 5 positives and 14 negatives, no operation or research result.')


if __name__=='__main__':
    R.mkdir()
    with (R/'verify5.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:
            check_admin()
            synthetic()
        except Exception:
            traceback.print_exc()
            raise
