"""Mainline-table rendering of the accepted pooled candidate-range bands (research 11, 2026-12-23).
Reads the three accepted bandx.json files at their accepted digests (receive_band.py calls #11264 AutoBot, #11266
Wayformer, #11267 DenseTNT; admin_band.py RESULT PASS for each) and writes, as new files only:
  * AutoBot and Wayformer: dense_bands/MAINLINE_BANDS_WOMD_AB_WF_20261223.md (values, for the mainline table that the
    owner forwards);
  * DenseTNT: dense_bands/DenseTNT-bandx-r1-mainline/MAINLINE_BANDS_WOMD_DT_20261223.md inside a new owner-only folder
    (owner_only.py protect fresh + private): its values stay in the restricted account.
Prints file names, digests and byte counts only, never a value.  Descriptive only: no tier, no ranking, no reading.
Numbers in mm, three decimals; a band's lower end rounded down and upper end rounded up (outward); the exact values are
the accepted files' own.  usage (from T5): python -I -B cl1329_keyan11/dense_bands/render_mainline_bands.py"""
import decimal
import hashlib
import importlib.util
import json
import os
from pathlib import Path

T = Path(r'D:\Codex\2026-10-23\task-5')
HERE = T / 'cl1329_keyan11/dense_bands'
ACCEPTED = {'ab': ('AutoBot', 11264, '4b0f9282efbc7ece6adfddce929f1a14f12e9776a86346232135423a96e3f961'),
            'wf': ('Wayformer', 11266, '59cea24a8c4d3f3479fabe297d25adb60a1c72f9b79a1b2de001db580ec8a31e'),
            'dt': ('DenseTNT', 11267, 'af8812ba40f8fd22a3146766c06647e307cf8b1d8efc807acb5785a16a555651')}
SEEDS = ('20261006', '20261007', '20261008')
ROWS = (('U1_minus_D', 'U1 − Del'), ('U32_minus_U1', 'U32 − U1'), ('Uall_minus_U32', 'Uall − U32'),
        ('Uall_minus_D', 'Uall − Del'))
FLAVOURS = (('raw', '原始（不弃权）'), ('abstain', '弃权（可退回）'))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def r3(x, mode):
    return str(decimal.Decimal(repr(x)).quantize(decimal.Decimal('0.001'), rounding=mode))


def point(x):
    return r3(x, decimal.ROUND_HALF_EVEN)


def band(b):
    return '[%s, %s]' % (r3(b[0], decimal.ROUND_FLOOR), r3(b[1], decimal.ROUND_CEILING))


def load(model):
    name, n, pin = ACCEPTED[model]
    raw = (HERE / ('%s-bandx-r1' % name) / 'bandx.json').read_bytes()
    assert sha(raw) == pin
    doc = json.loads(raw)
    g = doc['groups']
    assert g['model'] == name and g['pooled']['status'] == 'pooled' and g['ordered_ids_same'] is True
    return name, n, pin, doc


def section(model):
    name, n, pin, doc = load(model)
    g = doc['groups']
    p = g['pooled']
    out = ['## %s（WOMD，三颗：20261006、20261007、20261008）' % name, '',
           '来源：`T5\\cl1329_keyan11\\dense_bands\\%s-bandx-r1\\bandx.json`，SHA-256 `%s`（ssh_log #%d 取回，'
           '摘录 `%s`，绑定 `%s`）。' % (name, pin, n, doc['extraction'], doc['binding']), '',
           '范围：%d 个窗，其中候选数不少于 32 的 %d 个窗；三颗窗序相同、抽样矩阵相同，各差值三颗的支持窗相同。' % (
               p['windows'], p['aligned']), '',
           '每颗：先用同一批逐窗数重现该颗原来登记的点和带（14 个已存量，带端差不超过 1e-9 mm），再算差值。'
           '合并点为三颗点的等权平均；合并 95% 带为三颗在共用抽样行 M[0:2000] 上的重复均值逐行平均后取 '
           '0.025、0.975 分位。', '']
    for f, label in FLAVOURS:
        out += ['### %s' % label, '',
                '| 量 | 支持窗 | 合并点（mm） | 合并 95% 带（mm） | 20261006 点 [带] | 20261007 点 [带] | 20261008 点 [带] |',
                '|---|---|---|---|---|---|---|']
        for key, text in ROWS:
            k = 'alignment_%s_%s' % (f, key)
            c = p['cells'][k]
            if 'point' not in c:
                out.append('| %s | %d | 小格只报窗数 | — | — | — | — |' % (text, c['n']))
                continue
            seeds = []
            for s in SEEDS:
                x = g['seeds'][s]['cells'][k]
                seeds.append('%s %s' % (point(x['mean']), band(x['ci95'])))
            out.append('| %s | %d | %s | %s | %s |' % (text, c['n'], point(c['point']), band(c['band']),
                                                         ' | '.join(seeds)))
        out.append('')
    out += ['三段（U1 − Del、U32 − U1、Uall − U32）之和等于 Uall − Del，程序内已核（合并点差不超过 1e-9 mm）。'
            '本表只作描述，不分档、不排序、不作判读。', '']
    return out


def write_new(path, text):
    data = text.encode('utf-8')
    with path.open('xb') as fd:
        fd.write(data)
        fd.flush()
        os.fsync(fd.fileno())
    return data


def main():
    head = ['# WOMD 候选范围表：合并带（AutoBot、Wayformer）', '',
            '依据：`T5\\cl1342_pooled_bands_womd\\DISPATCH_POOLED_BANDS_WOMD_20261223.md`'
            '（aed372f978e85504c66b20c2fc1ad3a9bdd99e5ef0b9199a290141b24abcd9b5）。只交主线总表。'
            'DenseTNT 的同一张表留在受限账户内，不在本文件。', '']
    text = '\n'.join(head + section('ab') + section('wf'))
    p1 = HERE / 'MAINLINE_BANDS_WOMD_AB_WF_20261223.md'
    d1 = write_new(p1, text)
    print('wrote', p1.name, sha(d1), len(d1))
    spec = importlib.util.spec_from_file_location('acl_mainline', T / 'cl1330_keyan10/t1/exit_custody/owner_only.py')
    acl = importlib.util.module_from_spec(spec)
    src = (T / 'cl1330_keyan10/t1/exit_custody/owner_only.py').read_bytes()
    assert sha(src) == '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
    exec(compile(src, 'owner_only.py', 'exec'), acl.__dict__)
    acl.identity()
    folder = HERE / 'DenseTNT-bandx-r1-mainline'
    assert not os.path.lexists(folder)
    acl.protect(folder, fresh=True)
    head = ['# WOMD 候选范围表：合并带（DenseTNT，受限账户）', '',
            '依据：`T5\\cl1342_pooled_bands_womd\\DISPATCH_POOLED_BANDS_WOMD_20261223.md`'
            '（aed372f978e85504c66b20c2fc1ad3a9bdd99e5ef0b9199a290141b24abcd9b5）。数值不出受限账户，只经受限账户交主线总表。', '']
    p2 = folder / 'MAINLINE_BANDS_WOMD_DT_20261223.md'
    d2 = write_new(p2, '\n'.join(head + section('dt')))
    acl.private(p2, False)
    acl.private(folder, True)
    print('wrote', 'DenseTNT-bandx-r1-mainline/' + p2.name, sha(d2), len(d2), '(owner-only folder and file)')


if __name__ == '__main__':
    main()
