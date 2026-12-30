"""Offline CL149 release bridge. This module does not transmit, sign, or open any files.
The original holder authenticates the inputs, exclusive reservation and review.
"""
import hashlib
import json
import re

HOST = 'newslab-server-241'
TARGET = '10.4.42.241'
ROOT = '/home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01'
FILE = ROOT + '/cl149_gate.py'
SOURCE = '04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14'
PUB = '87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a'
STATIC8 = '6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39'
ROLE = 'SOFTWARE_ONLY_NO_DATA'
STEPS = {'01_s06_f3':20261006,'03_s07_f3':20261007}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def h(b):
    need(type(b) is bytes, 'bytes')
    return hashlib.sha256(b).hexdigest()


def digest(v):
    return type(v) is str and re.fullmatch('[a-f0-9]{64}',v) and v.strip('0')


def encode(obj):
    return (json.dumps(obj,sort_keys=True,allow_nan=False,ensure_ascii=False,separators=(',',':'))+'\n').encode()


def readback(pins, request, source, publication, number, meta, wrapper_rc, out, err):
    """Only the original operator's authenticated output. Never execute the request."""
    need(h(source)==SOURCE and h(publication)==PUB and
         pins==dict(request=h(request),source=SOURCE,publication=PUB),'release')
    need(type(number) is int and number>0 and number!=12867 and
         type(meta['n']) is int and number==meta['n'],'number')
    need(meta['host']==TARGET and meta['request_sha256']==pins['request'],'wire')
    need(type(wrapper_rc) is int and type(meta['rc']) is int and wrapper_rc==meta['rc']==0,'exit')
    expected=('MT241-Q7 STATIC1 '+PUB+'\n'+ROOT+'\ncl149_gate.py '+str(len(source))+
              ' '+SOURCE+'\nEND MT241-Q7\n').encode('ascii')
    need(h(err)==meta['stderr_sha256'] and not err,'stderr')
    need(h(out)==meta['stdout_sha256'] and out==expected,'stdout')
    return dict(kind='STATIC1_ONLY',host=HOST,path=FILE,number=number,request=pins['request'],
                stdout=h(out),release=PUB,source=SOURCE,history='UNVERIFIED',authorization=False)


def site(sw, package, three, installed, installed_pin, reviewed, review_pin, *, step, attempt):
    """Serialize the already verified site mapping. The independent keeper authenticates it.
    The review digest comes from the reviewer, never the workstation's own echo.
    """
    need(step in STEPS and digest(attempt) and sw.GATE==FILE and sw.HOST==HOST,'slot')
    need(h(installed)==installed_pin and h(reviewed)==review_pin and installed_pin!=review_pin,'pins')
    x=json.loads(installed)
    need(encode(x)==installed and x['kind']=='STATIC1_ONLY' and x['host']==HOST and x['path']==FILE
         and x['source']==SOURCE and x['release']==PUB and x['authorization'] is False
         and x['history']=='UNVERIFIED' and type(x['number']) is int and x['number']>0
         and x['number']!=12867 and digest(x['request']) and digest(x['stdout']),'static')
    files=sw.anchor_4(package,three)
    files['cl149_gate']=dict(path=FILE,real=FILE,sha256=SOURCE)
    proof=dict(host=HOST,scope=ROLE,step=step,seed=STEPS[step],attempt=attempt,
               release=PUB,files=files,installation=installed_pin,static8=STATIC8,
               gate_reviewed=True,imports_reviewed_before_entry=True,
               other_dependencies_covered_by_original_runner=True)
    need(encode(proof)==reviewed,'review')
    return encode(dict(proof,review=review_pin))


def check_site(site, step, attempt):
    """The original independent per-attempt pin covers this entire record."""
    need(step in STEPS and digest(attempt) and site['step']==step and
         type(site['seed']) is int and site['seed']==STEPS[step] and
         site['attempt']==attempt and site['host']==HOST and site['scope']==ROLE,'site scope')
    need(site['release']==PUB and site['static8']==STATIC8 and digest(site['installation'])
         and site['gate_reviewed'] is True and site['imports_reviewed_before_entry'] is True
         and site['other_dependencies_covered_by_original_runner'] is True and
         site['files']['cl149_gate']==dict(path=FILE,real=FILE,sha256=SOURCE),'site review')
    body=dict(site)
    pin=body.pop('review')
    need(h(encode(body))==pin and pin!=site['installation'],'review binding')


def lineage07(grant,ticket,site_pin,claim):
    """claim is the keeper's authenticated, atomic checkout result.
    Its prior references point to the two original desk reconciliations, not their data.
    No local set or file is a substitute for the keeper's persistent one-use lock.
    """
    issued=grant['issued']
    token=issued['issue_pin']
    scope=dict(step='03_s07_f3',seed=20261007,purpose='minimum_usability_gate')
    need(issued['scope']==scope and type(issued['scope']['seed']) is int and
         ticket['step']==scope['step'] and issued['parent']==ticket['parent']
         and issued['start']==ticket['start'] and grant['keeper_pin']==ticket['keeper_pin'],'07 identity')
    need(claim['fresh'] is True and claim['exclusive'] is True and
         claim['ticket']==ticket and claim['issue']==grant['issue'] and
         claim['issued']==issued and claim['site']==site_pin,'checkout')
    keys=('issue_pin','request','start','worker','reference','site')
    current=dict(issued,site=site_pin)
    need(all(digest(current[k]) for k in keys),'current hashes')
    prev=claim['prior']
    need(type(prev) is list and len(prev)==2,'prior count')
    for item,name in zip(prev,('01_s06_f3','02_s06_score')):
        need(item['step']==name and type(item['seed']) is int and item['seed']==20261006 and
             item['reconciled'] is True and digest(item['desk_receipt']) and
             all(digest(item[k]) for k in keys),'prior identity')
    numbers=[p['station'] for p in prev]+[claim['station']]
    need(all(type(n) is int and n>0 for n in numbers) and numbers[0]<numbers[1]<numbers[2],'sequence')
    need(all(len({prev[0][k],prev[1][k],current[k]})==3 for k in keys),'reused identity')
    return token
