"""The two production jobs of one seed on one card of 118.  usage: python -B tools/make_prod_jobs.py SET SEED_TAG CARD      (refuses to overwrite)
Fields are those of the check jobs (make_check_jobs.py, unchanged); only purpose, window selection, output place and the release path differ."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledger_4090_r2 as L  # noqa: E402

H = Path(__file__).resolve().parent.parent
P = '/home/thsxw/mtr_eval_118_20261212/prod_r1'
OUT = '/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212'


def main(name, tag, card):
    if tag != 's06' or card != 'gpu1':
        raise SystemExit('only seed 06 on GPU1 has a checkpoint, a configuration and finished checks')
    d = H / 'jobs' / name
    d.mkdir(parents=True)
    order = []
    for src, kind in (('gpu1_formal_off_s06', 'formal'), ('gpu1_cert_off_s06', 'certificate')):
        base = json.loads((H / 'jobs/checks_gpu1' / (src + '.json')).read_bytes())
        full = 'prod_%s_%s' % (kind, tag)
        new = dict(base, name=full, purpose='production', selection='all', out='%s/%s' % (OUT, full), ctl='%s/ctl/%s' % (P, full), spool='%s/spool/%s' % (P, full),
                   release='%s/release/%s.json' % (P, full), status_s=300)
        if {k for k in new if base.get(k) != new[k]} != {'name', 'purpose', 'selection', 'out', 'ctl', 'spool', 'release', 'status_s'} or new['strict'] is not False or new['batch'] != L.SIZE[kind]:
            raise SystemExit('a field differs that should not')
        data = (json.dumps(new, indent=1, sort_keys=True) + '\n').encode()
        (d / (full + '.json')).write_bytes(data)
        order.append('%s %s %s' % (full, L.sha_bytes(data), L.core_sha(new)))
    (d / 'ORDER.txt').write_bytes(('\n'.join(order) + '\n').encode())
    print('\n'.join(order))


if __name__ == '__main__':
    main(*sys.argv[1:])
