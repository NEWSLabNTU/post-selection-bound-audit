from pathlib import Path
import hashlib,shutil
t=Path(__file__).parent
d=t/'final07b/exception30'
shutil.copytree(t/'fix07/exception30',d)
f=d/'dispatch.py'
s=f.read_text().replace("sys.argv[1] in ('06','07')","sys.argv[1]=='07B'").replace("{'06':'newslab-server-241','07':'newslab-server139'}[seed]","'newslab-server139'")
s=s[:s.index("    if seed=='06'")]+"""    from exception30.recover import recover as action
"""+s[s.index("    print('SEALED'"):]
f.write_bytes(s.encode())
p=d/'recover.py'
s=p.read_text().replace("OUT=HOME/(RUN+'.CL1330')","PREV=HOME/(RUN+'.CL1330')\nOUT=HOME/(RUN+'.CL1330_07B')")
s=s.replace('def recover(*,authority,approved_sha):',"""PREVIOUS={'START':'bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf',
          'HOLD':'c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157',
          'EXIT':'4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'}
def validate(authority,approved_sha):
    need(sha(enc(authority))==approved_sha and authority['scope']=='07B_SUPPLEMENT_ONLY')
    need(authority['attempt']=='07B' and authority['previous']==PREVIOUS)
    need(authority['addendum']=='e598714a0e1989d9a1e8c5ee7f40eb5063e218aa7406c820d797a1b62bc98cba')
    need(authority['owner07b']=='55f21567e54dff27e126c3c82848e677be3bf75c6fc360c2a0d0ee0e0e4ff2da')
    need(authority['owner']=='9fd761610c2c28d8e87fc57782c889ccb3f9cf4c5e2a57808cb40ca762b3fe5c' and authority['request']==REQUEST and authority['run']==RUN and authority['review']=='PASS')
    need(all(digest(authority[k]) for k in ('implementation','independent_review')))
    need(authority['independent_review']!='d1281627ba286991ebe00ec132c6058b8341573e3774c5df2e80fac84aa27861')
def prior():
    need(not os.path.lexists(PREV/'SUPPLEMENT') and not os.path.lexists(PREV/'COMMON_STOP'))
    for n,h in PREVIOUS.items():
        p=(HOME/'MT_CL1330_07' if n=='EXIT' else PREV)/n
        need(p.resolve(strict=True)==p and p.is_file() and sha(p.read_bytes())==h)
def recover(*,authority,approved_sha):""")
i=s.index('    identity()\n')
s=s[:i]+"""    identity()
    validate(authority,approved_sha)
    prior()
"""+s[s.index('    os.umask',i):]
s=s.replace("        return save('SUPPLEMENT',enc(z))","""        prior()
        z.update(attempt='07B',previous=PREVIOUS)
        return save('SUPPLEMENT',enc(z))""")
p.write_bytes(s.encode())
