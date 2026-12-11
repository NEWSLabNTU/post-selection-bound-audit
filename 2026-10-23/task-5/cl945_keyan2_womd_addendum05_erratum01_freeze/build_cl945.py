"""CL945: build the frozen erratum 01 from draft r4 and the push staging folder. Refuses to overwrite.
Usage: python3 build_cl945.py "<freeze time, e.g. 2026-12-05 01:30>"
"""
import hashlib, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
FOLDER = 'cl945_keyan2_womd_addendum05_erratum01_freeze'
DRAFT = ('cl933_keyan2_heldout_v1_1_candidates_r8', 'ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md',
         '90babd4b9d554a4e720bb55d2432638280a6517e4b82d203fb3d9266748cc727')
RULING = 'RULINGS_2026-12-05_0128_womd_addendum05_erratum01.md'
OUT = 'WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md'
NAME = 'push_cl945_womd_addendum05_erratum01'
EXTRA = [('cl923_autobot_independent_check/CHECK_CL923_ERRATUM_01.md',
          '0d0474263ae146b494b7179ae4d089e334315f9fead91511eb029eacf7a82fdd')]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fsha(p):
    return sha(open(p, 'rb').read())


def main():
    t = sys.argv[1]
    assert os.path.basename(HERE) == FOLDER
    b = open(os.path.join(T5, DRAFT[0], DRAFT[1]), 'rb').read()
    assert sha(b) == DRAFT[2] and b'\r' not in b
    i = b.index(b'\n')
    head = b[:i].decode('utf-8')
    assert head.startswith('# ')
    tail = b[i:]
    text = ('# WOMD 训练与评估登记稿 v1.0 补充说明 05 勘误 01（冻结版）\n\n'
            '**冻结于 %s（UTC+08:00）**，依据负责人 2026-12-05 01:28 的裁定（`%s\\%s`）。'
            '正文与勘误草稿 r4（`%s\\%s`，SHA-256 `%s`）相同，改动有三处：本标题；本段；'
            '下面“草稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。'
            '自该行之后，以下全文与 r4 第 2 行以后逐字节相同。正文里“草稿”“未冻结、未推送”等字样是草稿的历史文字，'
            '冻结状态以本段为准。第 4 节所说随留出登记 v1.1 的推送一并打时间戳是当时的建议；'
            '本勘误在留出登记 v1.1 的推送之后单独推送。\n\n'
            '草稿原文的抬头：%s') % (t, FOLDER, RULING, DRAFT[0], DRAFT[1], DRAFT[2], head[2:])
    out = os.path.join(HERE, OUT)
    assert not os.path.exists(out)
    data = text.encode('utf-8') + tail
    open(out, 'wb').write(data)
    assert data.endswith(tail) and b.endswith(tail) and len(tail) == len(b) - len(head.encode('utf-8'))
    print(sha(data), OUT, len(data), 'tail', len(tail))
    dst = os.path.join(HERE, 'staging', NAME)
    assert not os.path.exists(dst)
    rows = []
    files = [(FOLDER + '/' + OUT, sha(data)), (FOLDER + '/' + RULING, None),
             (DRAFT[0] + '/' + DRAFT[1], DRAFT[2])] + EXTRA
    for rel, want in files:
        src = os.path.join(T5, *rel.split('/'))
        got = fsha(src)
        assert want is None or got == want, rel
        o = os.path.join(dst, *rel.split('/'))
        os.makedirs(os.path.dirname(o), exist_ok=True)
        shutil.copyfile(src, o)
        assert fsha(o) == got
        rows.append((rel, got))
    shutil.copyfile(os.path.join(HERE, 'README.md'), os.path.join(dst, 'README.md'))
    rows.append(('README.md', fsha(os.path.join(dst, 'README.md'))))
    rows.sort()
    with open(os.path.join(dst, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as f:
        for rel, d in rows:
            f.write('%s  %s\n' % (d, rel))
    print('rows', len(rows), 'sums', fsha(os.path.join(dst, 'SHA256SUMS.txt')))
    for rel, d in rows:
        print(d, rel)


if __name__ == '__main__':
    main()
