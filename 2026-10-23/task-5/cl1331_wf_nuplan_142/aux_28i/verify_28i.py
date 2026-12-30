"""One independent, symbolic hand table for the NEW administrative join only."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FILE = HERE / 'nw_receipts.py'
PIN = '45f756061cf1c8eb056d0f8bfdafad1290b16caf921daaa3a2f3ad7214acc5c6'
B4A, B4B = 'B4_SAME_FIRST', 'B4_PAIRED_DIFFERENCE'
YES, OPEN = 'ADMIN_MATCH', 'UNVERIFIED'
SAVED, ABSENT = 'EXISTING_VERIFIED', 'NOT_IN_NAMED_SUMMARY'
PROD, SCORE, RETEST = 'PRODUCTION_ACCEPTED', 'NOISE_SCORE_ACCEPTED', 'RETEST_ACCEPTED'
REF, OLD, HIST = 'C_REFERENCE_ACCEPTED', 'EXISTING_SUMMARY_ACCEPTED', 'SOURCE_ACCEPTED'

# Hand-authored expectations. Each row is (slot, symbolic object, event, reply).
EXAMPLES = {
    'N04': (('positive07','plus-campaign07',PROD,YES),
            ('zero06','null06',PROD,YES), ('zero07','null07',PROD,YES),
            ('zero08','null08',PROD,YES), ('item_custody','all-items','ITEM_CUSTODY_ACCEPTED',YES)),
    'N05': (('N1.1','amp-w',SCORE,YES), ('N1.2','amp-x',SCORE,YES),
            ('N1.3','amp-y',SCORE,YES), ('N1.4','amp-z',SCORE,YES),
            ('N1b.1','amp-w',SCORE,YES), ('N1b.2','amp-x',SCORE,YES),
            ('N1b.3','amp-y',SCORE,YES), ('N1b.4','amp-z',SCORE,YES),
            ('U32','fixed-U','U32_ACCEPTED',YES)),
    'N06': (('N2.1','repeat-j',RETEST,YES), ('N2.2','repeat-k',RETEST,YES),
            ('C.original_winner','first-choice',REF,YES),
            ('C.in.1','direction-u',REF,YES), ('C.in.2','direction-v',REF,YES)),
    'N12': ((B4A,'old-point',OLD,SAVED), (B4B,'old-paired-band',OLD,ABSENT)),
    'A04': (('primary_view','main-Q',HIST,YES),
            ('eval_order','order-all',HIST,YES), ('eligible_order','order-eligible',HIST,YES),
            ('pool_before_truncation','pool-original',HIST,YES),
            ('history_only','isolated-history',HIST,YES),
            ('anchor_including_missing','native-anchor-with-gaps',HIST,YES),
            ('recording_vehicle_day','original-map',HIST,YES),
            ('menu06','legal06',HIST,YES), ('menu07','legal07',HIST,YES),
            ('menu08','legal08',HIST,YES)),
}
checks = []


def check(name, actual, expected):
    print(name, 'observed=', actual, 'expected=', expected, flush=True)
    if actual != expected:
        raise AssertionError(name)
    checks.append(name)


def fixture(row):
    s = NW.Scope(row, ('Wayformer', 'nuPlan', 'development'), 'batch-' + row,
                 'release-B', ('06','07','08'), 'cohort-Z', 'main-Q' if row == 'A04' else '')
    pins, receipts, table = [], [], {}
    for name, subject, event, status in EXAMPLES[row]:
        pin = NW.Pin(s, name, subject, 'component-' + name, 'origin-' + name,
                     'transfer-' + row, 'holder-' + row, 'receipt-' + row,
                     'fixed-U' if row == 'N05' else '')
        pins.append(pin)
        receipts.append(NW.Receipt(replace(pin), event, True, True,
                                   status if row == 'N12' else ''))
        table[name] = status
    return s, tuple(pins), tuple(receipts), table


def alter(r, layer, delta):
    if layer == 'event':
        return replace(r, **delta)
    if layer == 'scope':
        return replace(r, pin=replace(r.pin, scope=replace(r.pin.scope, **delta)))
    return replace(r, pin=replace(r.pin, **delta))


def fail(name, row, ix, layer, code, **delta):
    assert len(delta) == 1
    s, pins, rr, _ = fixture(row)
    item = alter(rr[ix], layer, delta)
    if layer == 'expected':
        pins = pins[:ix] + (item.pin,) + pins[ix+1:]
    else:
        rr = rr[:ix] + (item,) + rr[ix+1:]
    rejected(name, s, pins, rr, code)


def rejected(name, s, pins, rr, code):
    try:
        NW.reconcile(s, pins, rr)
    except NW.Mismatch as exc:
        outcome = str(exc)
    else:
        outcome = 'NOT_REJECTED'
    check('reject/' + name, outcome, code)


if __name__ == '__main__':
    print('FICTITIOUS LOCAL FIELDS', sys.version, 'test', sha256(Path(__file__).read_bytes()).hexdigest())
    check('before', sha256(FILE.read_bytes()).hexdigest(), PIN)
    sys.path.insert(0, str(HERE))
    import nw_receipts as NW
    check('module', Path(NW.__file__).resolve() == FILE, True)
    for row in EXAMPLES:
        s, pins, rr, table = fixture(row)
        check(row+'/full', NW.reconcile(s, pins, rr), table)
        check(row+'/no-originals', NW.reconcile(s, (), ()), dict.fromkeys(table, OPEN))
        # One administrative component may arrive first. No status inheritance.
        only = dict.fromkeys(table, OPEN)
        key = next(iter(table))
        only[key] = table[key]
        check(row+'/one', NW.reconcile(s, pins, rr[:1]), only)
    s, pins, rr, table = fixture('N12')
    check('band-only', NW.reconcile(s, pins[1:], (replace(rr[1], summary_status=SAVED),)),
          {B4A:OPEN, B4B:SAVED})
    check('unverified-band', NW.reconcile(s, pins, (rr[0],replace(rr[1], summary_status=OPEN))),
          {B4A:SAVED, B4B:OPEN})
    s, pins, rr, table = fixture('A04')
    check('one-menu-missing', NW.reconcile(s, pins, rr[:-1]), dict(table, menu08=OPEN))

    fail('release','N04',0,'event','event',event='LAUNCH_APPROVED')
    fail('zero-seed','N04',2,'pin','binding',subject='null08')
    fail('partial-custody','N04',4,'event','attestation',complete=False)
    fail('custody-not-production','N04',4,'event','event',event=PROD)
    fail('zero-coverage','N04',1,'pin','binding',coverage='only-a-marker')
    fail('production-not-score','N05',0,'event','event',event=PROD)
    fail('conversion-not-score','N05',5,'event','event',event='ORDINARY_CONVERSION')
    fail('fixed-U','N05',2,'pin','binding',u32='another-U')
    fail('wrong-amplitude','N05',4,'expected','amplitude-pair',subject='amp-x')
    fail('signed-U-mix','N05',7,'expected','fixed-u32',u32='foreign')
    fail('misplaced-score','N06',0,'event','event',event=SCORE)
    fail('repeat-alias','N06',1,'expected','axis-alias',subject='repeat-j')
    fail('winner','N06',2,'pin','binding',subject='new-selection')
    fail('direction-alias','N06',4,'expected','axis-alias',subject='direction-u')
    fail('wrong-column','N12',1,'pin','binding',subject='marginal-band')
    fail('column-alias','N12',1,'expected','column-alias',subject='old-point')
    fail('not-status','N12',0,'event','summary-status',summary_status='RECOMPUTED')
    fail('unconfirmed-holder','N12',0,'pin','binding',holder='unrelated-party')
    fail('other-view','A04',1,'scope','scope',primary_view='secondary-Q')
    fail('other-order','A04',1,'pin','binding',subject='order-eligible')
    fail('wrong-subset','A04',2,'pin','binding',subject='common-intersection')
    fail('truncated-pool','A04',3,'pin','binding',subject='cut-pool')
    fail('mixed-history','A04',4,'pin','binding',subject='mixed')
    fail('anchor-gaps','A04',5,'pin','binding',subject='valid-only')
    fail('separate-day','A04',6,'pin','binding',subject='calendar-day')
    fail('menu-member','A04',8,'pin','binding',subject='legal06')
    fail('other-batch','N05',1,'scope','scope',batch='other')
    fail('other-version','N06',1,'scope','scope',version='release-A')
    fail('other-members','N04',3,'scope','scope',members=('08',))
    fail('other-support','A04',7,'scope','scope',support='common')
    fail('wrong-cell','N12',1,'scope','scope',cell=('Wayformer','WOMD','development'))
    fail('receipt-swap','N06',0,'pin','binding',receipt='another')
    fail('transfer-swap','N04',0,'pin','binding',transfer='another')
    fail('self-attest','N05',1,'pin','self-receipt',receipt='origin-N1.2')
    fail('unsigned','N06',0,'event','attestation',authenticated=False)
    fail('B4-cross','N04',1,'event','wrong-lane',summary_status=SAVED)
    rejected('duplicate', s, pins, rr+(rr[1],), 'duplicate-receipt')
    rejected('unbound', s, pins[1:], rr, 'binding')
    check('after', sha256(FILE.read_bytes()).hexdigest(), PIN)
    print('PASS',len(checks),'checks,',sum(n.startswith('reject/') for n in checks),'planned rejections')
