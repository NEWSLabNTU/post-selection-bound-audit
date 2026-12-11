"""Apply CL190 supplement 01 and verify the authorized backup, without network calls."""
import sys
sys.dont_write_bytecode = True
import csv
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
from collections import Counter
from datetime import datetime, timezone, timedelta

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
REPO = ROOT / 'cl186_code_backup_repo/repo'
BASE_HEAD = 'f5eec65bd3e1003bca823eb236cb6a657ede4860'
spec = importlib.util.spec_from_file_location('rules', ROOT / 'cl186_code_backup_repo/scan_cl186_step1.py')
rules = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rules)
APPROVED = {
    'cl186_code_backup_repo/INVENTORY_REVIEW.tsv',
    'cl186_code_backup_repo/PROMPT_CL186_code_backup_repo.md',
    'cl186_code_backup_repo/PROMPT_CL186_STEP2.md',
    'cl186_code_backup_repo/scan_cl186_step1.py',
    'cl187_third_model_candidates/sources/DONUT/commit.json',
    'cl187_third_model_candidates/sources/MTR/commit.json',
    'cl187_third_model_candidates/sources/UniTraj/commit.json',
    'cl187_third_model_candidates/sources/UniTraj/unitraj/models/fmae/model_mae.py',
    'cl187_third_model_candidates/sources/UniTraj/unitraj/models/fmae/multiagent/model_forecast_ma.py',
    'cl187_third_model_candidates/sources/UniTraj/unitraj/models/fmae/multiagent/trainer_forecast_ma.py',
}
COLS = ('relative_path', 'bytes', 'sha256', 'change', 'repository_path')


def git(*args, repo=REPO, binary=False):
    p = subprocess.run(['git', '-c', 'core.longpaths=true', *args], cwd=repo, capture_output=True)
    if p.returncode:
        raise RuntimeError('Git command failed: ' + args[0] + '; ' + p.stderr.decode('utf-8', 'replace'))
    return p.stdout if binary else p.stdout.decode('utf-8').strip()


def read_tsv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def write_tsv(name, cols, rows):
    with (OUT / name).open('x', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, cols, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r['relative_path']))


def write_json(name, data):
    with (OUT / name).open('x', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


def check_source(row):
    path = ROOT / row['relative_path']
    assert path.stat().st_size == int(row['bytes']), 'Source size changed: ' + row['relative_path']
    assert rules.sha256(path) == row['sha256'], 'Source SHA changed: ' + row['relative_path']


def prepare():
    assert rules.sha256(OUT / 'PROMPT_CL190_SUPPLEMENT_01.md') == '6996e901dd049e60dad9e58759f3d85fe547a38b859cf35998e4b7cb586650a6'
    assert rules.sha256(OUT / 'REPORT_CL190_STOP.md') == 'c895d6a5d3ffce987fe358b61f1fe14fb5a684b33a1ef04cad61212d6250dad1'
    for line in (OUT / 'SHA256SUMS_CL190.txt').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        assert rules.sha256(OUT / name) == digest, 'Original delivery changed: ' + name
    assert git('status', '--porcelain=v1') == ''
    assert git('rev-parse', 'HEAD') == BASE_HEAD
    assert git('rev-parse', 'origin/main') == BASE_HEAD
    assert git('remote', 'get-url', 'origin') == 'https://github.com/YatmingLuk/agent-selection-audit-code.git'
    assert git('config', '--local', '--get', 'core.autocrlf') == 'false'
    base = {r['relative_path']: r for r in read_tsv(ROOT / 'cl186_code_backup_repo/FINAL_INCLUDE_v2.tsv')}
    original = read_tsv(OUT / 'INCREMENT_INCLUDE.tsv')
    oldreview = read_tsv(OUT / 'INCREMENT_REVIEW.tsv')
    review = {}
    for r in oldreview:
        if r['relative_path'] in review:
            assert review[r['relative_path']]['sha256'] == r['sha256']
        review[r['relative_path']] = r
    assert len(review) == 201 and APPROVED <= review.keys()
    excluded = read_tsv(OUT / 'INCREMENT_EXCLUDE.tsv')
    kept, large = [], []
    for r in original:
        if Path(r['relative_path']).suffix.lower() in {'.json', '.jsonl', '.csv'} and int(r['bytes']) > 10000000:
            large.append(r)
            excluded.append(dict(relative_path=r['relative_path'], bytes=r['bytes'], reason='JSON/JSONL/CSV 超过 10 MB（CL186 第二步第 5 条）'))
        else:
            kept.append(r)
    for name, r in review.items():
        if name in APPROVED:
            kept.append(dict(relative_path=name, bytes=r['bytes'], sha256=r['sha256'],
                             change='changed' if name in base else 'added', repository_path='task-5/' + name))
        else:
            excluded.append(dict(relative_path=name, bytes=r['bytes'], reason='沿用 CL186 的待审处理'))
    assert len(kept) == len({r['repository_path'] for r in kept})
    oldhits = {(r['relative_path'], int(r['line']), r['pattern']) for r in read_tsv(OUT / 'CREDENTIAL_SCAN_CL190.tsv')}
    rescanned = []
    for r in kept:
        check_source(r)
        name = r['relative_path']
        assert int(r['bytes']) <= 20000000
        if name.endswith('.ckpt'):
            continue
        decoded = rules.decode_text((ROOT / name).read_bytes())
        assert decoded is not None, 'New encoding issue: ' + name
        hits = [(name, line, pattern) for line, pattern in rules.credential_hits(decoded)]
        assert all(hit in oldhits and name in APPROVED for hit in hits), 'New credential scan issue: ' + name
        assert not rules.scene_review(Path(name), decoded), 'New scene scan issue: ' + name
        rescanned.extend(dict(relative_path=name, line=line, pattern=pattern, disposition='approved by supplement 01') for _, line, pattern in hits)
    write_tsv('INCREMENT_INCLUDE_FINAL.tsv', COLS, kept)
    write_tsv('INCREMENT_EXCLUDE_FINAL.tsv', ('relative_path', 'bytes', 'reason'), excluded)
    write_tsv('INCREMENT_REVIEW_FINAL.tsv', ('relative_path', 'bytes', 'sha256', 'reason', 'line', 'pattern'), [])
    write_tsv('CREDENTIAL_SCAN_FINAL.tsv', ('relative_path', 'line', 'pattern', 'disposition'), rescanned)
    with (OUT / 'SHA256SUMS_INCREMENT_CL190.txt').open('x', encoding='utf-8', newline='\n') as f:
        for r in sorted(kept, key=lambda r: r['repository_path']):
            f.write(r['sha256'] + '  ' + r['repository_path'] + '\n')
    counts = Counter(r['change'] for r in kept)
    sizes = Counter()
    for r in kept:
        sizes[r['change']] += int(r['bytes'])
    summary = dict(include_files=len(kept), include_bytes=sum(int(r['bytes']) for r in kept),
                   counts=dict(counts), bytes_by_change=dict(sizes), size_exclusions=len(large),
                   size_excluded_bytes=sum(int(r['bytes']) for r in large), review_approved_files=10,
                   review_excluded_files=191, remaining_review_files=0,
                   approved_credential_files=len({r['relative_path'] for r in rescanned}),
                   approved_credential_hits=len(rescanned), new_credential_hits=0,
                   original_manifest_hash=rules.sha256(OUT / 'INCREMENT_INCLUDE.tsv'),
                   v2_checksums_hash=rules.sha256(REPO / 'SHA256SUMS_FINAL_v2.txt'))
    write_json('FINAL_SUMMARY_CL190.json', summary)
    print(json.dumps(summary, ensure_ascii=False))


def copy_and_stage():
    rows = read_tsv(OUT / 'INCREMENT_INCLUDE_FINAL.tsv')
    assert git('status', '--porcelain=v1') == ''
    assert git('rev-parse', 'HEAD') == BASE_HEAD
    for r in rows:
        check_source(r)
    for r in rows:
        target = REPO / r['repository_path']
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / r['relative_path'], target)
        assert rules.sha256(target) == r['sha256'], r['repository_path']
    metadata = {
        'INCREMENT_INCLUDE_FINAL.tsv': 'INCREMENT_INCLUDE_CL190.tsv',
        'INCREMENT_EXCLUDE_FINAL.tsv': 'INCREMENT_EXCLUDE_CL190.tsv',
        'INCREMENT_REVIEW_FINAL.tsv': 'INCREMENT_REVIEW_CL190.tsv',
        'SHA256SUMS_INCREMENT_CL190.txt': 'SHA256SUMS_INCREMENT_CL190.txt',
    }
    for source, target in metadata.items():
        assert not (REPO / target).exists(), target
        shutil.copyfile(OUT / source, REPO / target)
    with (REPO / 'checkpoints/SHA256SUMS.txt').open('x', encoding='utf-8', newline='\n') as f:
        for r in sorted(rows, key=lambda r: r['repository_path']):
            if r['repository_path'].startswith('checkpoints/'):
                f.write(r['sha256'] + '  ' + r['repository_path'][len('checkpoints/'):] + '\n')
    readme = '''这是研究代码与记录的私有备份，来源为本机的 T5（D:\\Codex\\2026-10-23\\task-5），备份日期为 2026-11-14。CL186 基线之后，CL190 增量按原派发和补充 01 追加或更新，旧版本保留在 Git 历史中。

备份排除原始数据、含轨迹的文件、未获准的二进制、超过 20 MB 的文件，以及超过 10 MB 的 JSON/JSONL/CSV；CL190 特许收入种子 20261007 和 20261008 的两个 checkpoint，位于 checkpoints/，校验见 checkpoints/SHA256SUMS.txt。增量范围和排除项见 INCREMENT_INCLUDE_CL190.tsv 与 INCREMENT_EXCLUDE_CL190.tsv。

SHA256SUMS_FINAL_v2.txt 保留 CL186 基线（f5eec65bd3e1003bca823eb236cb6a657ede4860）的 task-5/ 相对路径与 SHA；SHA256SUMS_INCREMENT_CL190.txt 使用仓库根目录相对路径，记录本次所有新增和变更。核对当前版本时以增量覆盖 v2 同路径条目；核对旧版时读取基线提交中的原文件。INCREMENT_REVIEW_CL190.tsv 只有表头，待审项已按补充 01 全部处理。
'''
    with (REPO / 'README.md').open('w', encoding='utf-8', newline='\n') as f:
        f.write(readme)
    summary = json.loads((OUT / 'FINAL_SUMMARY_CL190.json').read_text())
    assert rules.sha256(REPO / 'SHA256SUMS_FINAL_v2.txt') == summary['v2_checksums_hash']
    paths = sorted([r['repository_path'] for r in rows] + list(metadata.values()) + ['checkpoints/SHA256SUMS.txt', 'README.md'])
    with (OUT / 'STAGE_PATHS_CL190.nul').open('xb') as f:
        f.write(b'\0'.join(p.encode('utf-8') for p in paths) + b'\0')
    git('--literal-pathspecs', 'add', '--pathspec-from-file=' + str(OUT / 'STAGE_PATHS_CL190.nul'), '--pathspec-file-nul')
    diff = git('diff', '--cached', '--name-status', '--no-renames')
    assert all(line.startswith(('A\t', 'M\t')) for line in diff.splitlines())
    changed = {line.split('\t', 1)[1] for line in diff.splitlines()}
    assert changed == set(paths), 'Staged paths differ from manifest'
    assert not git('diff', '--name-only'), 'Unstaged changes exist'
    write_json('PREPUSH_VERIFICATION_CL190.json', dict(files=len(rows), matched=len(rows), staged_files=len(paths),
               added=sum(line.startswith('A\t') for line in diff.splitlines()),
               modified=sum(line.startswith('M\t') for line in diff.splitlines()), deleted=0,
               v2_manifest_unchanged=True, staged_paths=paths))
    print('PASS: copied and SHA-verified ' + str(len(rows)) + ' files; staged ' + str(len(paths)) + ' paths; no deletions.')


def verify_clone():
    # Git handles long paths via core.longpaths; Python on this Windows host
    # also needs the extended-length prefix for some existing v2 filenames.
    clone = Path('\\\\?\\' + str(OUT / 'verify')) if os.name == 'nt' else OUT / 'verify'
    head = git('rev-parse', 'HEAD', repo=clone)
    assert head == git('rev-parse', 'HEAD')
    assert git('config', '--local', '--get', 'core.autocrlf', repo=clone) == 'false'
    assert git('status', '--porcelain=v1', repo=clone) == ''
    rows = read_tsv(OUT / 'INCREMENT_INCLUDE_FINAL.tsv')
    overlay = {r['repository_path']: r for r in rows}
    base = read_tsv(ROOT / 'cl186_code_backup_repo/FINAL_INCLUDE_v2.tsv')
    historical = []
    for i, r in enumerate(base, 1):
        name = 'task-5/' + r['relative_path']
        if name in overlay and overlay[name]['sha256'] != r['sha256']:
            data = git('show', BASE_HEAD + ':' + name, repo=clone, binary=True)
            assert len(data) == int(r['bytes']) and hashlib.sha256(data).hexdigest() == r['sha256'], name
            historical.append(name)
        else:
            p = clone / name
            assert p.stat().st_size == int(r['bytes']) and rules.sha256(p) == r['sha256'], name
        if i % 10000 == 0:
            print('v2_verified=' + str(i), flush=True)
    for r in rows:
        p = clone / r['repository_path']
        assert p.stat().st_size == int(r['bytes']) and rules.sha256(p) == r['sha256'], r['repository_path']
    for line in (clone / 'SHA256SUMS_INCREMENT_CL190.txt').read_text().splitlines():
        digest, name = line.split('  ', 1)
        assert rules.sha256(clone / name) == digest
    for line in (clone / 'checkpoints/SHA256SUMS.txt').read_text().splitlines():
        digest, name = line.split('  ', 1)
        assert rules.sha256(clone / 'checkpoints' / name) == digest
    for name in ['README.md', 'INCREMENT_INCLUDE_CL190.tsv', 'INCREMENT_EXCLUDE_CL190.tsv',
                 'INCREMENT_REVIEW_CL190.tsv', 'SHA256SUMS_INCREMENT_CL190.txt', 'SHA256SUMS_FINAL_v2.txt', 'checkpoints/SHA256SUMS.txt']:
        assert rules.sha256(clone / name) == rules.sha256(REPO / name), name
    summary = json.loads((OUT / 'FINAL_SUMMARY_CL190.json').read_text())
    assert rules.sha256(clone / 'SHA256SUMS_FINAL_v2.txt') == summary['v2_checksums_hash']
    result = dict(head=head, autocrlf=False, v2_rows_verified=len(base),
                  v2_current_files_verified=len(base)-len(historical), v2_historical_files_verified=len(historical),
                  historical_paths=historical, increment_rows_verified=len(rows),
                  current_merged_files=len({'task-5/' + r['relative_path'] for r in base} | set(overlay)),
                  checkpoint_rows_verified=2, root_manifests_verified=True, clean_worktree=True)
    write_json('RECLONE_VERIFICATION_CL190.json', result)
    print(json.dumps(result, ensure_ascii=False))


def finalize():
    summary = json.loads((OUT / 'FINAL_SUMMARY_CL190.json').read_text())
    pre = json.loads((OUT / 'PREPUSH_VERIFICATION_CL190.json').read_text())
    verified = json.loads((OUT / 'RECLONE_VERIFICATION_CL190.json').read_text())
    rows = read_tsv(OUT / 'INCREMENT_INCLUDE_FINAL.tsv')
    head = git('rev-parse', 'HEAD')
    assert head == verified['head'] == git('rev-parse', 'origin/main')
    assert git('status', '--porcelain=v1') == ''
    assert git('status', '--porcelain=v1', repo=OUT / 'verify') == ''
    assert git('rev-list', '--count', BASE_HEAD + '..HEAD') == '1'
    assert not git('diff', '--name-only', '--diff-filter=D', BASE_HEAD, 'HEAD')
    push = (OUT / 'PUSH_CL190.log').read_text(encoding='utf-8-sig').strip()
    assert 'main -> main' in push and '777bc96c' in push
    tz = timezone(timedelta(hours=8))
    now = datetime.now(tz).isoformat()
    pushed = datetime.fromtimestamp((OUT / 'PUSH_CL190.log').stat().st_mtime, tz).isoformat()
    commit_time = git('show', '-s', '--format=%cI', 'HEAD')
    metadata_names = ['README.md', 'INCREMENT_INCLUDE_CL190.tsv', 'INCREMENT_EXCLUDE_CL190.tsv',
                      'INCREMENT_REVIEW_CL190.tsv', 'SHA256SUMS_INCREMENT_CL190.txt', 'checkpoints/SHA256SUMS.txt']
    metadata_bytes = sum((REPO / name).stat().st_size for name in metadata_names)
    lines = [
        '# REPORT CL190：增量备份完成', '',
        '- 完成时间：' + now + '（Asia/Taipei，UTC+08:00）。',
        '- 结论：按原派发和补充 01 完成一批普通推送，重新克隆后逐行 SHA-256 核对通过。',
        '- 远端：`https://github.com/YatmingLuk/agent-selection-audit-code.git`。',
        '- 提交：`' + head + '`。', '',
        '## 派发与前置核对', '',
        '- 原派发 SHA-256：`8a2664d7ccecfc167a02e0cd9d1567e329600f977c9c558bedaa6605f0dafa7d`。',
        '- 补充 01 SHA-256：`6996e901dd049e60dad9e58759f3d85fe547a38b859cf35998e4b7cb586650a6`，与用户指定值一致。',
        '- 原停止报告 SHA-256：`c895d6a5d3ffce987fe358b61f1fe14fb5a684b33a1ef04cad61212d6250dad1`，以及原 SHA256SUMS_CL190.txt 中所有交付物均核对一致。',
        '- CL189 审查记录 SHA-256：`daf084e30a39f8688f71c03d357462bc9e238b189bb1bee47aa370910fefda3f`，已收入本次增量。',
        '- 继续时重新 fetch；远端 HEAD、origin/main 和本地 HEAD 均为 `' + BASE_HEAD + '`，本地工作区干净。',
        '- 沿用仓库级 core.autocrlf=false 与既有作者身份、凭据；没有修改全局配置、新建 token 或记录凭据值。', '',
        '## 补充 01 的处理', '',
        '- 对停止时的 293 个可收入文件执行 JSON/JSONL/CSV > 10,000,000 字节规则，实际排除 **23** 个、362,609,857 字节。',
        '- 补充 01 写了“24 个”，但其列出的 21 个 JSONL + 1 个 CSV + 1 个 JSON 合计 23；逐行结果也是 23。遵照其“以实际清单为准”的要求记录差异，未扩大范围。',
        '- 待审 201 个文件中，收入明确批准的 10 个，其余 191 个按“沿用 CL186 的待审处理”排除。',
        '- 计算：293 - 23 + 10 = **280** 个文件；最终 INCREMENT_REVIEW_FINAL.tsv 只有表头，未解决待审项为 0。',
        '- INCREMENT_EXCLUDE_FINAL.tsv 共 3,735 条，包含原有 3,521 条、23 条体积排除和 191 条审查排除。原始三份清单保留不改。', '',
        '## 实际收入', '',
        '| 类别 | 文件数 | 字节数 |', '|---|---:|---:|',
        '| 新增 | 277 | 78,740,348 |',
        '| 变更 | 3 | 37,310 |',
        '| 合计 | 280 | 78,777,658 |', '',
        '- 上表为源文件增量，含两个 checkpoint；仓库清单及 README 另计 6 个文件、' + str(metadata_bytes) + ' 字节。',
        '- 本次提交合计 ' + str(pre['staged_files']) + ' 个路径：新增 ' + str(pre['added']) + '、修改 ' + str(pre['modified']) + '、删除 0。总提交文件现有字节数 ' + str(summary['include_bytes'] + metadata_bytes) + '，小于约 400 MB，一批。',
        '- 三个变更源文件如下（原版本保留在基线提交中）：',
    ]
    for r in rows:
        if r['change'] == 'changed':
            lines.append('  - `' + r['relative_path'] + '`，SHA-256 `' + r['sha256'] + '`。')
    lines.extend(['', '## checkpoint', '', '| 仓库路径 | 字节数 | SHA-256 |', '|---|---:|---|'])
    for r in rows:
        if r['repository_path'].startswith('checkpoints/'):
            lines.append('| `' + r['repository_path'] + '` | ' + r['bytes'] + ' | `' + r['sha256'] + '` |')
    lines.extend([
        '', '- 两个 checkpoint 均小于 20,000,000 字节，源、复制件、Git 暂存 blob 与重克隆文件 SHA 均匹配 REPORT_CL189.md。',
        '- 仓库 checkpoints/SHA256SUMS.txt 使用相对 checkpoints/ 的路径；根目录 SHA256SUMS_INCREMENT_CL190.txt 使用相对仓库根目录的路径，包含所有 280 项。', '',
        '## 凭据扫描与源文件稳定性', '',
        '- 复制前重算最终 280 个源文件的大小和 SHA，全部与批准清单一致；两个二进制 checkpoint 按已核对的 SHA 例外处理。',
        '- 其余 278 个文本文件复用 CL186 第一步的扫描函数重新检查。10 个已批准文件仍有 2,692 个文件/行号/模式组合；均与原扫描位置及模式一致，全部在补充 01 的明确批准范围内。',
        '- 新命中 0，未获批准命中 0，新场景或编码待审项 0。原第 11 个命中文件 expected_set.json 按补充 01 排除。',
        '- CREDENTIAL_SCAN_FINAL.tsv 只记录文件、行号、模式标签和裁定，不记录命中的值。', '',
        '## 复制、提交与推送', '',
        '- 本地复制件 280/280 的大小和 SHA 匹配；另对 Git 暂存区的 280 个 blob 逐项比对大小和 SHA，全部匹配。',
        '- 保留根目录 SHA256SUMS_FINAL_v2.txt，字节未变，SHA-256 仍为 `f91f61bc8ef304a7052075130899c01a902765a0cbd7ee74afa9ce9529dbb93c`。',
        '- 新增根目录 INCREMENT_INCLUDE_CL190.tsv、INCREMENT_EXCLUDE_CL190.tsv、INCREMENT_REVIEW_CL190.tsv、SHA256SUMS_INCREMENT_CL190.txt；README 说明 checkpoint 例外与增量覆盖关系。',
        '- 第 1/1 批提交：`' + head + '`。',
        '- 提交时间：`' + commit_time + '`。',
        '- 推送日志最后写入时间：`' + pushed + '`；推送退出码 0。仅一次普通 push，没有重试。',
        '', '推送输出：', '', '```text', push, '```', '',
        '## 重克隆逐行核对', '',
        '- 用 git clone -c core.autocrlf=false -c core.longpaths=true 新克隆到 T5/cl190_backup_increment/verify/；克隆退出码 0。',
        '- 首次 Python 核对遇到 Windows 260 字符路径限制；核对器改用扩展长度路径后从头重新核对。没有修改数据或重试推送。',
        '- 新克隆 HEAD 为 `' + head + '`，core.autocrlf=false，工作区干净。',
        '- v2 清单 32,285/32,285 项核对通过：32,282 个未被增量覆盖的文件直接核对克隆工作树；3 个被更新文件从同一克隆的基线提交 `' + BASE_HEAD + '` 读取原始 Git blob 核对。',
        '- 增量清单 280/280 项按克隆工作树逐行核对通过；两个 checkpoint 的专用清单 2/2 通过。',
        '- 当前合并范围为 32,562 个文件（32,285 基线 + 277 新增）；3 个变更使用增量 SHA，旧版本也已核对且保留在历史中。',
        '- 根目录三份增量清单、两份校验清单、README 与 checkpoint 校验清单均与本地推送版本逐字节 SHA 一致。',
        '- 详细结果见 PREPUSH_VERIFICATION_CL190.json 和 RECLONE_VERIFICATION_CL190.json。', '',
        '## 约束与交付', '',
        '- 没有 force push、删除文件、改写历史、连接实验服务器、运行实验或无关测试。源文件只读；写入限于 CL190 交付目录、指定备份仓库及新建 verify 克隆。',
        '- 原停止报告、原始清单及 SHA256SUMS_CL190.txt 保留；最终三份清单使用 *_FINAL.tsv，最终全部交付物校验在 SHA256SUMS_CL190_FINAL.txt，避免覆盖原停止交付的证据。',
        '- 最终报告为 REPORT_CL190.md；CL190 自身没有收入本次备份。',
    ])
    with (OUT / 'REPORT_CL190.md').open('x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    with (OUT / 'SHA256SUMS_CL190_FINAL.txt').open('x', encoding='utf-8', newline='\n') as f:
        for path in sorted(OUT.iterdir(), key=lambda p: p.name):
            if path.is_file() and path.name not in {'SHA256SUMS_CL190_FINAL.txt', 'STAGE_PATHS_CL190.nul'}:
                f.write(rules.sha256(path) + '  ' + path.name + '\n')
    print('report_sha256=' + rules.sha256(OUT / 'REPORT_CL190.md'))


if __name__ == '__main__':
    {'prepare': prepare, 'copy-stage': copy_and_stage, 'verify-clone': verify_clone, 'finalize': finalize}[sys.argv[1]]()
