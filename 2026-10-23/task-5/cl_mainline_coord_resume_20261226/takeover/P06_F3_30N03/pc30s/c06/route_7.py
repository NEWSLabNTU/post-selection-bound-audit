"""Offline CL149 release bridge. This module does not transmit, sign, or open any files.
The original holder authenticates the inputs, exclusive reservation and review.
"""
import hashlib
import json
import re

HOST = 'newslab-server-241'
TARGET = '10.4.42.241'
ROOT = '/home/thsxw/cl131/cl149_gate'
FILE = ROOT + '/cl149_gate.py'
SOURCE = '3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8'
PUB = 'f6edbd9fa873be47394eab83b43a1635a4dd1fd2c0e3798cfbfc642a16f784ec'
STATIC8 = '6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39'
ROLE = 'SOFTWARE_ONLY_NO_DATA'
STEPS = {'01_s06_f3':20261006}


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


# The installation slot binds the coordinator's independent path review.
# Actual file bytes and imports are required anew in the current interpreter.
REVIEW = '96f96cc8222babb1b4697c131b368b17cf8682793f6e61aee737cb2ec94703da'
S03 = '56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9'

def site(sw, package, three, installed, installed_pin, reviewed, review_pin, *, step, attempt):
    """Serialize the already verified site mapping. The independent keeper authenticates it.
    The review digest comes from the reviewer, never the workstation's own echo.
    """
    need(step in STEPS and digest(attempt) and sw.GATE==FILE and sw.HOST==HOST,'slot')
    need(h(installed)==installed_pin and h(reviewed)==review_pin and installed_pin!=review_pin,'pins')
    x=json.loads(installed)
    need(installed_pin==REVIEW and encode(x)==installed and x['approved'] is True
         and x['role_review']=='deployment' and x['scope']==ROLE
         and x['issue']=='P06_F3_30N03' and x['step']==step=='01_s06_f3'
         and x['seed']==STEPS[step] and x['s03']==S03
         and x['gate']==dict(path=FILE,real=FILE,sha256=SOURCE)
         and x['publication']==PUB and x['required_live_identity'] is True
         and x['history']=='UNVERIFIED' and x['operational_read_permission'] is False,
         'S03 path review')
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
    need(site['release']==PUB and site['static8']==STATIC8 and site['installation']==REVIEW
         and site['gate_reviewed'] is True and site['imports_reviewed_before_entry'] is True
         and site['other_dependencies_covered_by_original_runner'] is True and
         site['files']['cl149_gate']==dict(path=FILE,real=FILE,sha256=SOURCE),'site review')
    body=dict(site)
    pin=body.pop('review')
    need(h(encode(body))==pin and pin!=site['installation'],'review binding')
