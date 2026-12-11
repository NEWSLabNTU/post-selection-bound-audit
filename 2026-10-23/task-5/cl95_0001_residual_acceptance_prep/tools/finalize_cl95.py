#!/usr/bin/env python3
"""CL v0.95: render FIXTURE_RESULTS.md from the fixture JSON, then write DELIVERY_MANIFEST.sha256 (every file in the cl95
directory except the manifest itself).  Writes only inside cl95."""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
CL95 = Path(r'D:\Codex\2026-10-23\task-5\cl95_0001_residual_acceptance_prep')


def main():
    doc = json.loads((CL95 / 'evidence' / 'fixture_results.json').read_text(encoding='utf-8'))
    lines = ['# CL v0.95 夹具结果', '',
             '`python -B -I tools\\fixtures_cl95.py`（Windows Python %s，numpy 2.0.2）。全部在本地运行，**未调用 `accept_residual`**。' % doc['python'],
             '脚本把 `accept_residual`、`launch`、`detach`、`run` 替换成抛异常的函数，只把函数体语句按行号从源码取出单独执行；审计钩子拦截 socket 连接、子进程，以及写到 cl95 之外的文件。',
             '标 SYNTHETIC 的值是合成值，不进草稿配置。回执只在内存中解码。', '',
             '合计 %d/%d。' % (doc['ok'], doc['total']), '',
             '**这些夹具不能说明：** 当前树、当前账本、服务器文件现状、真实 Landlock、真实场景与检查器结果。', '',
             '| ID | 类别 | 内容 | 结果 |', '|---|---|---|---|']
    for r in doc['results']:
        lines.append('| %s | %s | %s | %s |' % (r['id'], r['kind'], r['what'], '符合' if r['ok'] else '不符'))
    lines += ['', '## 过程登记', '',
              '- 第 1 次运行：夹具脚本自身的 `exec` 作用域写错，A1 处退出（NameError）。第 2 次运行 44/45：P1 的期望值是我写错（`h5` 是 `{path, sha256}` 绑定，不是路径字符串）。都只改夹具脚本，未改任何被测源码。第 3 次运行 45/45。',
              '- A9 是如实登记：驱动不查 `acceptance` 的重复 `batch_id`，第 1474 行取第一条。', '']
    (CL95 / 'FIXTURE_RESULTS.md').write_bytes('\n'.join(lines).encode('utf-8'))
    rows = []
    for p in sorted(CL95.rglob('*')):
        if p.is_file() and p.name != 'DELIVERY_MANIFEST.sha256':
            rows.append('%s  %s' % (hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(CL95).as_posix()))
    (CL95 / 'DELIVERY_MANIFEST.sha256').write_bytes(('\n'.join(rows) + '\n').encode('utf-8'))
    print(len(rows), 'files in manifest')


if __name__ == '__main__':
    main()
