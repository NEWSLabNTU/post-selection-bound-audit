"""CL943: build the two frozen files of held-out registration v1.1 from the reviewed candidates.
Usage: python3 build_cl943.py "<freeze time, e.g. 2026-12-05 01:21>"
Writes two files beside this script; refuses to overwrite. Each frozen file = new title + freeze paragraph +
kept heading line + the candidate from its line 2 on, byte for byte.
"""
import hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
SUPP = ('cl940_keyan2_heldout_v1_1_candidates_r11', 'CANDIDATE_CL940_HELDOUT_SUPPLEMENT_DISPLACEMENT_r11.md',
        'c9ad8286c4cca5ceaecae1834d441a51336f63b0714001e1f8b3ee1af6bf19ed')
VP = ('cl940_keyan2_heldout_v1_1_candidates_r11', 'HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r8.md',
      '92e62f553653274feb14241652cffe4a5e7ab0bc84f86278124519d3969e510e')
V10 = ('cl413_rulings_1635_freeze_heldout', 'HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',
       '739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87')
FOLDER = 'cl943_keyan2_heldout_v1_1_freeze'
RULING = 'RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md'
OUT_S = 'HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md'
OUT_V = 'HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(spec):
    b = open(os.path.join(T5, spec[0], spec[1]), 'rb').read()
    assert sha(b) == spec[2], 'digest differs: ' + spec[1]
    assert b'\r' not in b
    return b


def split(b):
    i = b.index(b'\n')
    head = b[:i].decode('utf-8')
    assert head.startswith('# ')
    return head[2:], b[i:]          # heading text, tail starting with the newline that ends line 1


def write(name, text_head, tail):
    p = os.path.join(HERE, name)
    assert not os.path.exists(p), 'exists: ' + name
    data = text_head.encode('utf-8') + tail
    with open(p, 'wb') as f:
        f.write(data)
    return data


def main():
    t = sys.argv[1]
    assert os.path.basename(HERE) == FOLDER
    assert sha(open(os.path.join(T5, V10[0], V10[1]), 'rb').read()) == V10[2]
    s = load(SUPP)
    s_head, s_tail = split(s)
    common = ('自该行之后，以下全文与候选稿第 2 行以后逐字节相同。正文里“未冻结”“草稿”“候选”等字样是候选稿的历史文字，'
              '冻结状态以本段为准。')
    head_s = ('# nuPlan 留出录制第二轮登记 v1.1 位移份额补充文本（冻结版）\n\n'
              '**冻结于 %s（UTC+08:00）**，依据负责人 2026-12-05 01:19 的裁定（`%s\\%s`）。'
              '本件是留出登记 v1.1 的第二个组成文件。正文与候选稿 r11（`%s\\%s`，SHA-256 `%s`）相同，改动有三处：'
              '本标题；本段；下面“候选稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。%s\n\n'
              '候选稿原文的抬头：%s') % (t, FOLDER, RULING, SUPP[0], SUPP[1], SUPP[2], common, s_head)
    fs = write(OUT_S, head_s, s_tail)
    assert fs.endswith(s_tail) and s.endswith(s_tail) and len(s_tail) == len(s) - len(('# ' + s_head).encode('utf-8'))
    v = load(VP)
    v_head, v_tail = split(v)
    head_v = ('# nuPlan 留出录制第二轮登记 v1.1 版本页（冻结版）\n\n'
              '**冻结于 %s（UTC+08:00）**，依据负责人 2026-12-05 01:19 的裁定（`%s\\%s`）。'
              '留出登记 v1.1 由两个文件组成：v1.0 冻结件（`%s\\%s`，SHA-256 `%s`）与位移份额补充文本的冻结版'
              '（`%s\\%s`，SHA-256 `%s`）。第 1 节第 2 项所说在冻结时填入的文件名与完整摘要，即本段所列。'
              '正文与版本页候选 r8（`%s\\%s`，SHA-256 `%s`）相同，改动有三处：'
              '本标题；本段；下面“候选稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。%s\n\n'
              '候选稿原文的抬头：%s') % (t, FOLDER, RULING, V10[0], V10[1], V10[2], FOLDER, OUT_S, sha(fs),
                                  VP[0], VP[1], VP[2], common, v_head)
    fv = write(OUT_V, head_v, v_tail)
    assert fv.endswith(v_tail) and v.endswith(v_tail)
    print(sha(fs), OUT_S, len(fs))
    print(sha(fv), OUT_V, len(fv))
    print('tail bytes identical: supplement %d, version page %d' % (len(s_tail), len(v_tail)))


if __name__ == '__main__':
    main()
