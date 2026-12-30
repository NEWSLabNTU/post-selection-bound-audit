"""Build the ordinary outer installer library only. No private parameters."""
from hashlib import sha256
PINS={'software':'cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82',
      'kit':'d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b',
      'join':'4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b',
      'control':'c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e'}
HEAD="""# 29Q. Import in the trusted installer only after independent verification.
from hashlib import sha256
from pathlib import Path
import types,os
def h(b):return sha256(b).hexdigest()
def need(test,why):
    if not test:raise ValueError(why)
def checked(p,pin):
    raw=p.read_bytes()
    need(h(raw)==pin,'code')
    return raw
def unpack(name):
    raw=PARTS[name]
    need(h(raw)==PINS[name],'part')
    obj=types.ModuleType(name)
    exec(compile(raw,name+'.py','exec'),vars(obj))
    return obj
D=Path('.')
SOFT=PINS['software']
def load(p,pin):
    need(p==D/'software.py' and pin==SOFT,'helper')
    return vars(unpack('software'))
"""
TAIL="""
class Installer:
    D=D
    SOFT=SOFT
    load=staticmethod(load)
    complete_tree=staticmethod(complete_tree)

def install(*,sealed,committed_growth,approved_fields,approved_index,approved_trust):
    # Authentication, current grant, budget lock and one-use debit are external.
    K,J=unpack('kit'),unpack('join')
    need(sealed['approval']==approved_fields and sealed['trust']==approved_trust
         and J.key(sealed['index'])==J.key(approved_index),'approved-fields')
    return K.install_once(Installer,J,committed_growth=committed_growth,**sealed)
"""
def build(parts):
    if set(parts)!=set(PINS):raise ValueError('parts')
    for name,pin in PINS.items():
        if sha256(parts[name]).hexdigest()!=pin:raise ValueError(name)
    text=parts['control'].decode('utf8')
    tree=text[text.index('def overlay(assembled,'):text.index('def reconcile(')]
    libs={k:parts[k] for k in ('software','kit','join')}
    data=('PINS='+repr(PINS)+'\nPARTS='+repr(libs)+'\n'+HEAD+tree+TAIL).encode('utf8')
    compile(data,'outer.py','exec')
    return data
