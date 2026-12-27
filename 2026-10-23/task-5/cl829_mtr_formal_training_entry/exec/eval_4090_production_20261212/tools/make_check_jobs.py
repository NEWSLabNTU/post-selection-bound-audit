"""Write the check jobs for one card into jobs/<set>/ and the order file.  usage: python -B make_check_jobs.py gpu1|gpu0 (refuses to overwrite)"""
import hashlib
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
E118 = '/home/thsxw/mtr_eval_118_20261212'
P = E118 + '/prod_r1'
IN = '/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212'
OUT = '/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212'
CARD = {'gpu1': 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'gpu0': 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'}
SEL = [k * 2915 // 32 for k in range(32)]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    card = sys.argv[1]
    cfg = H / 'payload' / ('EVAL_FORMAL_118_%s.json' % card.upper())
    base = dict(schema='cl829-mtr-ledger-job-v1', purpose='check', mode='real', seed=20261006, selection=SEL, windows_jsonl=IN + '/WINDOWS.jsonl',
                windows_jsonl_sha256='9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', windows_total=2915, inputs_root=IN + '/windows',
                input_producer='build_dev_inputs.py 5287d048, 241 all_01', r4_dir=E118 + '/tree/label_free_entry/throughput', tools_dir=E118 + '/tools', build_module='formal_model_118',
                entry_dir='/home/thsxw/mtr_formal_118/smoke_v1/entry', formal_config='%s/payload/%s' % (P, cfg.name), formal_config_sha256=sha(cfg), lineage=E118 + '/payload/WEIGHTS_06_E40.json',
                checkpoint_sha256='d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb', gpu_uuid=CARD[card], gpu_name='NVIDIA GeForce RTX 4090',
                local_free_min=40 * 10 ** 9, out_free_min=500 * 10 ** 9, lab_drive_wait_s=1800, status_s=60)
    F, C = dict(kind='ledger', packing='formal', batch=128, order='natural', workers=3), dict(kind='ledger', packing='certificate', batch=1, order='natural', workers=8)
    first = [('formal_off', dict(F, strict=False)), ('cert_off', dict(C, strict=False))]
    jobs = first if card == 'gpu0' else [
        ('future128', dict(kind='future', packing='formal', batch=128, strict=False, workers=3)), first[0], ('formal_strict', dict(F, strict=True)), first[1], ('cert_strict', dict(C, strict=True)),
        ('formal_off_b', dict(F, strict=False, workers=1)), ('formal_perm', dict(F, strict=False, order='permuted')), ('formal_batch64', dict(F, strict=False, batch=64)),
        ('cert_off_b', dict(C, strict=False, workers=12)), ('future1', dict(kind='future', packing='certificate', batch=1, strict=False, workers=3)),
        ('originals', dict(kind='originals', packing='formal', batch=128, strict=False, workers=3, selection='all'))]
    d = H / 'jobs' / ('checks_' + card)
    d.mkdir(parents=True)
    order = []
    for name, kw in jobs:
        full = '%s_%s_s06' % (card, name)
        j = dict(base, name=full, out='%s/%s' % (OUT, full), ctl='%s/ctl/%s' % (P, full), spool='%s/spool/%s' % (P, full), **kw)
        (d / (full + '.json')).write_bytes((json.dumps(j, indent=1, sort_keys=True) + '\n').encode())
        order.append('%s %s' % (full, sha(d / (full + '.json'))))
    (d / 'ORDER.txt').write_bytes(('\n'.join(order) + '\n').encode())
    print('\n'.join(order))


if __name__ == '__main__':
    main()
