from pathlib import Path
D=Path(__file__).resolve().parent
s=(D/'test_ac2.py').read_text('utf8')
s=s.replace(' grant.counter_key=fx.issuer',""" db.execute('CREATE TABLE external30(run,kind,body,proof,UNIQUE(run,kind))')
 grant.counter_key=fx.issuer""")
s=s.replace('exec(src)',"""base=base.replace('def scenario(case,tmp):','''import hmac
fx.Toy.sign=lambda toy,data:hmac.digest(toy.label,data,'sha512')
def scenario(case,tmp):''')
exec(src)""")
exec(s)
