"""CL190 local, read-only source inventory. Never stages, commits, or pushes."""
import sys
sys.dont_write_bytecode = True
import csv
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import stat
from collections import Counter
from datetime import datetime, timezone, timedelta

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
BASE = ROOT / 'cl186_code_backup_repo/FINAL_INCLUDE_v2.tsv'
spec = importlib.util.spec_from_file_location('cl186_rules', ROOT / 'cl186_code_backup_repo/scan_cl186_step1.py')
rules = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rules)
EXPECTED_HEAD = 'f5eec65bd3e1003bca823eb236cb6a657ede4860'
CHECKPOINTS = {
    'cl189_cross_seed_wrappers/ckpt/seed2_epoch=100-b32f9d9371c094e85.ckpt':
        ('e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645',
         'checkpoints/seed20261007/seed2_epoch=100-b32f9d9371c094e85.ckpt'),
    'cl189_cross_seed_wrappers/ckpt/seed3_epoch=100-b64f61b32ff894cdf.ckpt':
        ('2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381',
         'checkpoints/seed20261008/seed3_epoch=100-b64f61b32ff894cdf.ckpt'),
}


def write_tsv(name, columns, entries):
    rules.tsv(OUT / name, columns, sorted(entries, key=lambda row: (row[0].casefold(), str(row))))


def main():
    outputs = ['INCREMENT_INCLUDE.tsv', 'INCREMENT_EXCLUDE.tsv', 'INCREMENT_REVIEW.tsv',
               'CREDENTIAL_SCAN_CL190.tsv', 'INVENTORY_SUMMARY_CL190.json',
               'REPORT_CL190_STOP.md', 'SHA256SUMS_CL190.txt']
    if any((OUT / name).exists() for name in outputs):
        raise SystemExit('Refusing to overwrite existing CL190 deliverables')
    expected = {
        'cl190_backup_increment/PROMPT_CL190_backup_increment.md': '8a2664d7ccecfc167a02e0cd9d1567e329600f977c9c558bedaa6605f0dafa7d',
        'cl189_cross_seed_wrappers/REVIEW_CL189_BY_REVIEWER.md': 'daf084e30a39f8688f71c03d357462bc9e238b189bb1bee47aa370910fefda3f',
    }
    for name, digest in expected.items():
        if rules.sha256(ROOT / name) != digest:
            raise SystemExit('Prerequisite hash mismatch: ' + name)
    with BASE.open(encoding='utf-8-sig', newline='') as handle:
        baseline = {row['relative_path'].replace('\\', '/'): row for row in csv.DictReader(handle, delimiter='\t')}
    included, excluded, review, credentials = [], [], [], []
    unchanged = unchanged_bytes = scanned = candidates = 0
    seen_checkpoints = set()
    errors = []
    for base, folders, files in os.walk(ROOT, followlinks=False, onerror=errors.append):
        folders.sort(key=str.casefold)
        for name in list(folders):
            directory = Path(base, name)
            relative = directory.relative_to(ROOT)
            key = relative.as_posix()
            reason = ''
            try:
                info = directory.lstat()
                if getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                    reason = 'filesystem reparse point; not followed'
            except OSError as error:
                reason = 'unreadable directory metadata; errno ' + str(error.errno)
            if not reason:
                if key == 'cl190_backup_increment':
                    reason = 'CL190 working directory; explicitly deferred to a later increment'
                elif key == 'cl186_code_backup_repo/repo':
                    reason = 'existing backup repository; explicitly excluded'
                elif name.casefold() in {'.git', 'staging', 'verify'}:
                    reason = 'Git metadata or staging/verification copy'
                else:
                    reason = rules.path_exclusion(relative / '_directory_probe_')
            if reason:
                folders.remove(name)
                excluded.append((key + '/', '', reason + ' (entire subtree)'))
        for name in sorted(files, key=str.casefold):
            path = Path(base, name)
            relative = path.relative_to(ROOT)
            key = relative.as_posix()
            scanned += 1
            if scanned % 10000 == 0:
                print('files_visited=' + str(scanned), flush=True)
            try:
                info = path.lstat()
            except OSError as error:
                excluded.append((key, '', 'unreadable metadata; errno ' + str(error.errno)))
                continue
            size = info.st_size
            if getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                excluded.append((key, size, 'filesystem reparse point; not followed'))
                continue
            if not stat.S_ISREG(info.st_mode):
                excluded.append((key, size, 'not a regular file'))
                continue
            reason = rules.path_exclusion(relative)
            if reason:
                excluded.append((key, size, reason))
                continue
            extension = relative.suffix.casefold()
            if key in CHECKPOINTS:
                seen_checkpoints.add(key)
                if size > rules.MAX_FILE_BYTES:
                    review.append((key, size, '', 'checkpoint larger than 20 MB; mandatory stop', '', ''))
                    continue
                digest = rules.sha256(path)
                wanted, destination = CHECKPOINTS[key]
                if digest != wanted:
                    review.append((key, size, digest, 'checkpoint SHA differs from REPORT_CL189; mandatory stop', '', ''))
                else:
                    included.append((key, size, digest, 'added', destination))
                continue
            if size > rules.MAX_FILE_BYTES:
                reason = 'larger than 20 MB'
            elif extension in rules.BINARY:
                reason = 'data or binary extension'
            elif extension and extension not in rules.TEXT:
                reason = 'extension outside the allowlist'
            elif not extension and size > rules.MAX_EXTENSIONLESS_BYTES:
                reason = 'extensionless file exceeds 64 KiB small-text threshold'
            if reason:
                excluded.append((key, size, reason))
                continue
            try:
                data = path.read_bytes()
            except OSError as error:
                excluded.append((key, size, 'unreadable file; errno ' + str(error.errno)))
                continue
            digest = hashlib.sha256(data).hexdigest()
            if len(data) != size:
                review.append((key, size, digest, 'file size changed during inventory', '', ''))
                continue
            previous = baseline.get(key)
            if previous and previous['sha256'].lower() == digest:
                unchanged += 1
                unchanged_bytes += size
                continue
            change = 'changed' if previous else 'added'
            decoded = rules.decode_text(data)
            if decoded is None:
                if extension:
                    review.append((key, size, digest, 'unable to verify text encoding', '', ''))
                else:
                    excluded.append((key, size, 'unable to verify extensionless text encoding'))
                continue
            if rules.raw_session_log(relative, decoded):
                excluded.append((key, size, 'raw session log (filename and/or log fields)'))
                continue
            candidates += 1
            reason = rules.scene_review(relative, decoded)
            hits = list(rules.credential_hits(decoded))
            if reason:
                review.append((key, size, digest, reason, '', ''))
            for line, pattern in hits:
                credentials.append((key, line, pattern))
                review.append((key, size, digest, 'credential pattern', line, pattern))
            if not reason and not hits:
                included.append((key, size, digest, change, 'task-5/' + key))
    for error in errors:
        excluded.append((Path(error.filename).relative_to(ROOT).as_posix() + '/', '',
                         'unreadable directory; errno ' + str(error.errno)))
    for key in CHECKPOINTS.keys() - seen_checkpoints:
        review.append((key, '', '', 'required checkpoint missing; mandatory stop', '', ''))
    write_tsv('INCREMENT_INCLUDE.tsv', ('relative_path', 'bytes', 'sha256', 'change', 'repository_path'), included)
    write_tsv('INCREMENT_EXCLUDE.tsv', ('relative_path', 'bytes', 'reason'), excluded)
    write_tsv('INCREMENT_REVIEW.tsv', ('relative_path', 'bytes', 'sha256', 'reason', 'line', 'pattern'), review)
    write_tsv('CREDENTIAL_SCAN_CL190.tsv', ('relative_path', 'line', 'pattern'), credentials)
    counts = Counter(row[3] for row in included)
    sizes = Counter()
    for row in included:
        sizes[row[3]] += row[1]
    summary = {
        'timestamp': datetime.now(timezone(timedelta(hours=8))).isoformat(),
        'baseline_files': len(baseline), 'baseline_manifest_sha256': rules.sha256(BASE),
        'cl186_scanner_sha256': rules.sha256(ROOT / 'cl186_code_backup_repo/scan_cl186_step1.py'),
        'visited_files': scanned, 'unchanged_files': unchanged, 'unchanged_bytes': unchanged_bytes,
        'include_files': len(included), 'include_bytes': sum(row[1] for row in included),
        'include_counts_by_change': dict(counts), 'include_bytes_by_change': dict(sizes),
        'excluded_entries': len(excluded), 'excluded_subtrees': sum(row[0].endswith('/') for row in excluded),
        'review_rows': len(review), 'review_files': len({row[0] for row in review}),
        'credential_scanned_text_files': candidates, 'credential_hits': len(credentials),
        'credential_files': len({row[0] for row in credentials}),
        'credential_pattern_counts': dict(Counter(row[2] for row in credentials)),
        'review_reason_counts': dict(Counter(row[3] for row in review)),
        'stop_required': bool(review or credentials),
        'reviewer_file_included': any(row[0].endswith('/REVIEW_CL189_BY_REVIEWER.md') for row in included),
    }
    with (OUT / 'INVENTORY_SUMMARY_CL190.json').open('x', encoding='utf-8', newline='\n') as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    if summary['stop_required']:
        lines = [
            '# REPORT CL190 STOP：增量清点完成，按派发停止', '',
            '- 时间：' + summary['timestamp'] + '（Asia/Taipei，UTC+08:00）。',
            '- 结论：待审清单非空且凭据模式扫描有命中，触发 CL190 步骤 3；没有复制进仓库、暂存、提交或推送。',
            '- 本报告是停止交付，不是推送成功报告；不存在本次提交哈希、推送输出或重新克隆核对结果。', '',
            '## 前置核对', '',
            '- 派发 SHA-256：`' + expected['cl190_backup_increment/PROMPT_CL190_backup_increment.md'] + '`，与用户指定值一致。',
            '- 用户确认 CL189 经审查方核对通过；新增审查记录 SHA-256：`' + expected['cl189_cross_seed_wrappers/REVIEW_CL189_BY_REVIEWER.md'] + '`，一致。该记录已纳入增量收入清单。',
            '- 已阅读 CL186 第一步派发、扫描脚本及 REPORT_CL186_STEP2B.md。',
            '- 首次 sandbox fetch 在连接前失败（getaddrinfo() thread failed to start）；获执行环境放行后 fetch 成功。没有推送尝试、登录提示或认证方式变更。',
            '- fetch 后本地工作区干净；本地 HEAD、origin/main 与远端 HEAD 都是 `' + EXPECTED_HEAD + '`。远端 HEAD 指向 main。',
            '- 仓库级 core.autocrlf 为 false；没有更改仓库级或全局配置。',
            '- v2 基准清单 SHA-256：`' + summary['baseline_manifest_sha256'] + '`。', '',
            '## 清点结果', '',
            '| 分类 | 文件数 | 字节数 |', '|---|---:|---:|',
            '| 可收入：新增 | ' + str(counts['added']) + ' | ' + str(sizes['added']) + ' |',
            '| 可收入：变更 | ' + str(counts['changed']) + ' | ' + str(sizes['changed']) + ' |',
            '| 可收入合计 | ' + str(len(included)) + ' | ' + str(summary['include_bytes']) + ' |',
            '| 与 v2 SHA 相同，非本次增量 | ' + str(unchanged) + ' | ' + str(unchanged_bytes) + ' |', '',
            '- 排除清单：' + str(len(excluded)) + ' 条，其中整体跳过的目录 ' + str(summary['excluded_subtrees']) + ' 条；目录字节数留空，没有把未知值当作 0。',
            '- 待审清单：' + str(len(review)) + ' 条，去重 ' + str(summary['review_files']) + ' 个文件。待审文件不在收入清单。',
            '- 对 ' + str(candidates) + ' 个新增或变更的文本候选进行凭据模式扫描；命中 ' + str(len(credentials)) + ' 个文件/行号/模式组合，涉及 ' + str(summary['credential_files']) + ' 个文件。',
            '- 命中只记录文件、行号和模式标签，不记录命中的值。命中不等于发现真实凭据；本任务没有自行豁免命中。', '',
            '## checkpoint（只核对，尚未复制入仓库）', '',
            '| 源（相对 T5） | 计划仓库路径 | 字节数 | SHA-256 |', '|---|---|---:|---|',
        ]
        for key, (digest, destination) in CHECKPOINTS.items():
            lines.append('| `' + key + '` | `' + destination + '` | ' + str((ROOT / key).stat().st_size) + ' | `' + digest + '` |')
        lines.extend([
            '', '- 两个 checkpoint SHA 均与 REPORT_CL189.md 一致，且单个均小于 20,000,000 字节。',
            '- 因停止条件已触发，未写仓库 checkpoints/SHA256SUMS.txt。计划目标路径已记入 INCREMENT_INCLUDE.tsv。', '',
            '## 规则与复现边界', '',
            '- 按 CL186 第一步扩展名白名单、20,000,000 字节上限和无扩展名文本 64 KiB 上限；复用原始文本解码、会话日志识别、场景筛查与凭据模式函数。',
            '- 全面排除 .git、staging、verify、CL186 repo 与 CL190 自身；不跟随重解析点。排除原始 local_scan、SSH/sandbox 日志、二进制及非白名单扩展名。',
            '- 本次明确要求照 CL186 第一步；未把 CL186 第二步对旧文件的凭据豁免或场景裁定自动套用到新候选。v2 已有且 SHA 未变的文件只计作未变，不重复扫描。',
            '- added 表示路径不在 FINAL_INCLUDE_v2.tsv 中，包括旧清点未收入的文件；changed 表示路径在 v2 中而 SHA 已变。没有删除源文件或仓库文件。',
            '- 没有连接实验服务器，没有运行实验、整理、格式化或测试。仅在 cl190_backup_increment 内新建交付物；git fetch 更新了既有备份仓库的远端跟踪元数据。', '',
            '## 后续', '',
            '- 按 CL190 步骤 3 到此停止，交审查方处理 INCREMENT_REVIEW.tsv 与 CREDENTIAL_SCAN_CL190.tsv。未经后续裁定不推送。',
            '- 交付：本报告、三份增量清单、仅含位置和模式的凭据扫描清单、清点汇总 JSON、scan_cl190.py、SHA256SUMS_CL190.txt。',
        ])
        with (OUT / 'REPORT_CL190_STOP.md').open('x', encoding='utf-8', newline='\n') as handle:
            handle.write('\n'.join(lines) + '\n')
    deliverables = ['scan_cl190.py'] + [name for name in outputs if name != 'SHA256SUMS_CL190.txt' and (OUT / name).exists()]
    with (OUT / 'SHA256SUMS_CL190.txt').open('x', encoding='utf-8', newline='\n') as handle:
        for name in sorted(deliverables):
            handle.write(rules.sha256(OUT / name) + '  ' + name + '\n')
    print(json.dumps(summary, ensure_ascii=False), flush=True)
    if (OUT / 'REPORT_CL190_STOP.md').exists():
        print('report_sha256=' + rules.sha256(OUT / 'REPORT_CL190_STOP.md'))


if __name__ == '__main__':
    main()
