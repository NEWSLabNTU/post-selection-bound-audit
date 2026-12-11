"""Read-only checks; the returned-child digest is independently reconstructed."""
import hashlib,json
def digest(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,indent=2)+'\n').encode('utf8')
def verify_b(spawns,role,status,exitcode,number_added,published,continued,refusal):
    expected=('A1','stopped',1,1,False,False)
    if (role,status,exitcode,number_added,published,continued)!=expected or spawns!=['A1'] or not refusal:
        raise ValueError('F2b: one acknowledged stopped A1 and a rejected remote launch required')
def verify_c(fault,actual_after,reconstructed):
    if fault['changed_bytes']!=1 or fault['original_sha256']==fault['disk_sha256'] or fault['original_sha256']!=reconstructed or fault['disk_sha256']!=actual_after or not fault['delivered'] or fault['role']!='A1' or fault['exitcode']!=1:
        raise ValueError('F2c: one byte and two independent matching digest bindings required')
