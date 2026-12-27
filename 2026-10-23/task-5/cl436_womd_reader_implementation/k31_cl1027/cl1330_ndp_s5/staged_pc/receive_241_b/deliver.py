"""Single-role verification and atomic delivery. Never opens scientific inputs or transfer peers."""
import os,sys,time,json,hashlib
from pathlib import Path
if __name__!='__main__':
    import stat
    from custody import token,parse,pack,need,sha,checked,publish

FIELDS=set('attempt context boot grant_sha role source_attempt source_pin pid tick exit_sha handoff_sha rc issued_ns secret'.split())
ROLES={'K6','T1','a02'}
def role_file(role,is_live=False):
    need(role in ROLES)
    if is_live:
        need(role=='T1')
        return 'live_T1.json'
    return 'release_'+role+'.json'

def verify_one(raw,pin,role,r,grant_sha,now_ns,is_live=False):
    import parent,site_resources
    need(role in ROLES and 0<len(raw)<=4096 and sha(raw)==token(pin))
    doc=parse(raw)
    fields=(FIELDS-{'exit_sha','rc'})|{'detach_sha'} if is_live else FIELDS
    need(set(doc)==fields and raw==(json.dumps(doc,sort_keys=True,ensure_ascii=True,separators=(',',':'),
                                               allow_nan=False)+'\n').encode('ascii'))
    a=r['scope']
    t=parent.Ticket(**dict(r['ticket'],cpu_set=tuple(r['ticket']['cpu_set'])))
    need(t.context==sha(pack(a)) and t.attempt=='E9-S5-125705-a01-r3')
    res=a['resources']
    row,=[x for x in res['reservations'] if x['role']==role]
    need(row['status'] in ('running','outstanding'))
    need((doc['role'],doc['attempt'],doc['context'],doc['boot'],doc['grant_sha'])==
         (role,t.attempt,t.context,res['boot'],token(grant_sha)))
    need(type(doc['pid']) is int and doc['pid']>1)
    if is_live:need(role=='T1' and row['status']=='outstanding' and doc['tick'] is not None)
    else:need(type(doc['rc']) is int and doc['rc']==0)
    need((type(doc['tick']) is int and doc['tick']>0) or
         (role=='T1' and doc['tick'] is None and row['status']=='outstanding'))
    if row['status']=='running':need((doc['pid'],doc['tick'])==(row['pid'],row['tick']))
    need(type(doc['issued_ns']) is int and a['issued_ns']<=doc['issued_ns']<=now_ns<t.end_ns)
    need(sha(bytes.fromhex(token(doc['secret'])))==token(row['live_pin' if is_live else 'release_pin']))
    validate=site_resources.validate_live if is_live else site_resources.validate_release
    need(validate(raw,t,row,res['boot'],grant_sha,now_ns)==doc)
    return doc

def place(root,role,raw,pin,grant_sha,package,is_live):
    import fcntl,site_resources
    admin=root/'admin'
    name=role_file(role,is_live)
    need(root.resolve(strict=True)==root and admin.resolve(strict=True)==admin)
    need(admin.stat().st_uid==os.getuid() and stat.S_IMODE(admin.stat().st_mode)==0o700)
    r=parse(checked(root/'grant.json',grant_sha))
    need(r['scope']['package_sha256']==package and r['root']==str(admin))
    need(site_resources.boot()==r['scope']['resources']['boot'])
    def live():
        need(not any(os.path.lexists(admin/x) for x in ('closed.json','stopped.json','outer.exit.json')))
        path=admin/'capacity_000001.json'
        need(path.resolve(strict=True)==path and path.is_file() and path.stat().st_nlink==1)
        first=parse(path.read_bytes())
        need(first['context']==r['ticket']['context'] and first['at_ns']>=r['scope']['issued_ns'])
        # The single existing parent holds this directory lock throughout schedule().
        fd=os.open(root,os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:pass
            else:raise ValueError('no active parent')
        finally:os.close(fd)
        now=time.time_ns()
        doc=verify_one(raw,pin,role,r,grant_sha,now,is_live)
        if is_live:
            need(not os.path.lexists(admin/'release_T1.json'))
        elif role=='T1' and os.path.lexists(admin/'live_T1.json'):
            p=admin/'live_T1.json'
            need(p.resolve(strict=True)==p and p.stat().st_nlink==1 and stat.S_IMODE(p.stat().st_mode)==0o400)
            prior=site_resources.read_notice(admin,'live_T1.json')
            record=verify_one(prior,sha(prior),role,r,grant_sha,now,True)
            need(all(doc[k]==record[k] for k in ('source_attempt','source_pin','pid','tick')))
            need(record['issued_ns']<=doc['issued_ns'])
    lock=os.open(admin,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        live()
        dst=publish(admin,name,raw,pin,live)
        need(site_resources.read_notice(admin,name)==raw)
    finally:os.close(lock)
    print(json.dumps(dict(role=role,file=dst.name,sha256=pin,bytes=len(raw),grant=grant_sha,
                          context=r['ticket']['context'],placed_ns=time.time_ns()),sort_keys=True))
