"""Summarize the pre-recorded CL784 program index without opening any new source."""
from collections import defaultdict
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
binding = re.compile(r'\b(?:K\b|N_OCC|N_SLOTS|N_ALIGNED|SEEDS?|NUM_AGENTS|M_MM|M_REF|EXPECTED_[A-Z_]+)\s*[:=]'
                     r'|\b(?:A|K)\b.{0,12}(?:14|15|[-+] 1)|\b(?:14|15)\b.{0,30}(?:slot|agent|delet|swap|candidate)'
                     r'|(?:slot|agent|delet|swap|candidate|assert|require|range).{0,30}\b(?:14|15|423|1_647_996|1647996)\b'
                     r'|\bo.{0,8}/\s*14\b|\br_i\b.{0,12}14\b|auto[Bb]ot|seed-2|seed-3'
                     r'|(?:L_w?|L).{0,30}(?:1-26|27-52|53)|LW_LAYERS|m-mm|m-reading|2026100[678]', re.I)
raw = (HERE / 'PROGRAM_AUDIT.txt').read_text(encoding='utf-8').splitlines()
files = []
refs = defaultdict(list)
current = None
for row in raw:
    if row.startswith('PROGRAM '):
        _, group, digest, path, _ = row.split(' ', 4)
        current = [group, digest, path, []]
        files.append(current)
    elif row.startswith('RECORDED '):
        _, source, digest, path = row.split(' ', 3)
        refs[(path, digest)].append(source)
    else:
        m = re.match(r'^(\d+): (.*)$', row)
        if current is not None and m:
            line, code = m.groups()
            if binding.search(code):
                current[3].append(line)
print('CL\tpath\tsha256\tmodel_specific_code_lines_candidates\tmatching_digest_records\tWayformer_31slot_version')
for group, digest, path, line_numbers in files:
    print('\t'.join((group, path, digest, ','.join(line_numbers) or '未见直接候选；查依赖及原始索引',
                     ';'.join(refs[path, digest]) or '该路径没有同摘要清单命中',
                     '没有找到已绑定版本（见查找范围与缺口）')))
