"""Only nonnumeric routing tokens. No actual column, table, values or computation."""
from pathlib import Path
from hashlib import sha256
from types import ModuleType
from dataclasses import replace
import sys,traceback,contextlib
D=Path(__file__).resolve().parent
PIN='6d19f7fa5f8cfe638cf7fd4f49b9eedb348991c70c97e07765378c0fd7d922a3'


def eq(name,actual,expected):
    print(name,'observed',repr(actual),'expected',repr(expected),flush=True)
    if actual!=expected:
        raise AssertionError(name)


class Endpoint:
    identity='toy-consumer'
    def __init__(self):
        self.calls=[]
    def bind_column(self,order):
        self.calls.append(('column',order.source.seed))
        return ('field selector',order.source.seed)
    def bind_registered_reduction(self,order):
        self.calls.append(('stock',order.source.seed))
        return ('stock selector',order.source.seed)


def main():
    src=(D/'b4_link.py').read_bytes()
    eq('adapter',sha256(src).hexdigest(),PIN)
    b=sys.modules['test_b4_link']=ModuleType('test_b4_link')
    exec(compile(src,'b4_link.py','exec'),b.__dict__)
    fixtures=(
        ('existing-column',('same-top1-maximum','common-support','registered-weighting','registered-band-status')),
        ('approved-stock',('ordered-window','recording-day-city','eligible-with-structural-zeros',
          's0-and-complete-legal-replacements','stored-top1-identity','registered-loss-or-gain')))
    sink=Endpoint()
    for route,roles in fixtures:
        for s in (20261006,20261007,20261008):
            origin=b.Source(('Wayformer','nuPlan','dev'),s,
                '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e',
                'B4/same-top1/reoptimize-legal-replacements','toy-version','toy-object-'+str(s),
                'toy-producer','toy-roster','toy-native-and-day',tuple((x,'toy-'+x) for x in roles))
            order=b.Order(origin,route,'toy-order-'+route,'toy-consumer')
            other=replace(origin)
            eq(route,b.bind(s,route,order,other,sink),
               ('field selector' if route=='existing-column' else 'stock selector',s))
        frozen=tuple(sink.calls)
        cases=[('seed',order,replace(other,seed=20261006)),
               ('source identity',order,replace(other,version='different')),
               ('domain or plan',order,replace(other,domain=('Wayformer','nuPlan','other'))),
               ('wrong estimand',order,replace(other,purpose='unchanged-winner-share')),
               ('no authority',replace(order,approval=''),other),
               ('route',replace(order,route='unrequested'),other),
               ('consumer',replace(order,consumer='unrelated'),other)]
        bad=replace(other,fields=other.fields[:-1])
        cases.append(('field map',replace(order,source=bad),bad))
        for why,auth,x in cases:
            try:
                b.bind(s,route,auth,x,sink)
            except b.Unbound as err:
                eq(route+' reject',str(err),why)
            else:
                raise AssertionError('not rejected '+why)
        eq('no extra handoffs',tuple(sink.calls)==frozen,True)
    eq('metadata only',sink.calls,[(k,s) for k in ('column','stock') for s in (20261006,20261007,20261008)])
    print('PASS B4 6 dispatch selectors, 16 negative cases. No column or reduction executed.')


if __name__=='__main__':
    with (D/'records/b4.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try: main()
        except Exception:
            traceback.print_exc()
            raise
