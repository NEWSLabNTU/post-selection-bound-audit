"""CL674: cut the verbatim quotes for V1 (provenance), V3 and V4 out of the record files, so that no quote is typed by hand.
Each spec names a file, a line and a start and end marker; the quote is the exact text of that line from the start marker through
the end marker. Writes the manifest (JSON) and a Markdown quotes section that the report assembly pastes in unchanged.
usage: python -I -B make_quotes.py <new manifest json> <new quotes section md>
"""
import hashlib
import json
import pathlib
import sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
SPECS = [
    # id, property, file (under T5), line, start marker, end marker
    ('q01', 'V3', r'cl196_womd_probe_stage0\REPORT_CL196_FINAL.md', 36, '方案二只尝试一次', 'env_stage0_py39_plan2`'),
    ('q02', 'V3', r'cl196_womd_probe_stage0\REPORT_CL196_FINAL.md', 40, '| Python', '3.9.23 |'),
    ('q03', 'V3', r'cl196_womd_probe_stage0\REPORT_CL196_FINAL.md', 41, '| TensorFlow CPU', '`tensorflow-cpu`） |'),
    ('q04', 'V3', r'cl196_womd_probe_stage0\REPORT_CL196_FINAL.md', 44, '| ScenarioNet', 'commit_id 已核对 |'),
    ('q05', 'V3', r'cl196_womd_probe_stage0\REPORT_CL196_FINAL.md', 45, '| MetaDrive', '0.4.3 |'),
    ('q06', 'V3', r'cl250_womd_eval_ledger_forward\REPORT_CL250.md', 9, 'A2 以', '失敗 0。'),
    ('q07', 'V3', r'cl250_womd_eval_ledger_forward\REPORT_CL250.md', 9, 'CL196 三支原腳本', '清單一致。'),
    ('q08', 'V3', r'cl250_womd_eval_ledger_forward\convert_shards_cl250.py', 3, 'Calls the pinned converter', 'source fields.'),
    ('q09', 'V3', r'cl208_womd_train_full_data\REPORT_CL208.md', 126, '| 转换，Python', '| 1.23.5 |'),
    ('q10', 'V3', r'cl208_womd_train_full_data\REPORT_CL208.md', 122, '两次使用相同的转换环境', '相同的写出环境。'),
    ('q11', 'V3', r'cl208_womd_train_full_data\REPORT_CL208.md', 240, '00008 于', '以退出码 23 结束'),
    ('q12', 'V3', r'cl211_womd_train_repilot\REPORT_CL211.md', 3, '最终状态：PASS', '100/100 分片均有 DONE'),
    ('q13', 'V3', r'cl211_womd_train_repilot\REPORT_CL211.md', 15, '全量从 13:34 启动', '完成最终原生读取验收。'),
    ('q14', 'V3', r'cl211_womd_train_repilot\REPORT_CL211.md', 77, '于 2026-11-15T15:36:28', '将余下分片暂停线'),
    ('q15', 'V3', r'cl211_womd_train_repilot\REPORT_CL211.md', 38, '转换与 writer 的解释器', 'export PYTHONHASHSEED=0'),
    ('q16', 'V3', r'cl211_womd_train_repilot\REPORT_CL211.md', 42, '| metadata.tracks_to_predict', '只删除此键 |'),
    ('q17', 'V3', r'cl211_womd_train_repilot\REPORT_CL211.md', 44, '| 输出根目录', 'cache_v2/converted_v2 |'),
    ('q18', 'V1', r'cl213_womd_training\PROMPT_CL213_womd_training.md', 8, '训练数据', '（100 个根目录）'),
    ('q19', 'V1', r'cl213_womd_training\PROMPT_CL213_womd_training.md', 17, '训练根目录列表', '按分片序号升序）'),
    ('q20', 'V1', r'cl213_womd_training\REPORT_CL213_START.md', 13, '构建 100 根', '完整数据集'),
    ('q21', 'V1', r'cl213_womd_training\REPORT_CL213_RESTART.md', 45, '数据 100 根', '486484 样本'),
    ('q22', 'V1', r'cl211_womd_train_repilot\REPORT_CL211.md', 73, '最终确认四个清理根', 'raw 均保留。'),
    ('q23', 'V1', r'cl211_womd_train_repilot\REPORT_CL211.md', 65, '对 repilot_b、cache_v1、converted_v1', '核对任务归属'),
    ('q24', 'V1', r'cl208_womd_train_full_data\REPORT_CL208.md', 3, '其他 99 个分片未启动', 'DONE 数为 0'),
    ('q25', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 24, '缓存 3,233,006,171 B', '684,668.820627 B。'),
    ('q26', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 26, 'A 转换 23.836760 s', '178.188450 s。'),
    ('q27', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 12, 'H5 + file_list 共', '367,003,128,067 B。'),
    ('q28', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 15, '三次控制器活动时长合计', '人工核对间隔）。'),
    ('q29', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 95, '完整用时', 'final_aggregate.json。'),
    ('q30', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 28, '以 B 转换+writer 总时长外推', '约 0.717 小时'),
    ('q31', 'V4', r'cl211_womd_train_repilot\REPORT_CL211.md', 55, '最初最多 8 个分片并行', '记录 df'),
    ('q32', 'V4', r'cl208_womd_train_full_data\REPORT_CL208.md', 230, '| 转换', '25.569228 s |'),
    ('q33', 'V4', r'cl208_womd_train_full_data\REPORT_CL208.md', 231, '| 原生写出及 file_list', '69.636413 s |'),
    ('q34', 'V4', r'cl208_womd_train_full_data\REPORT_CL208.md', 235, '| 新缓存', '1,232,664,001 B |'),
    ('q35', 'V4', r'cl208_womd_train_full_data\REPORT_CL208.md', 236, '| 新转换目录', '332,076,272 B |'),
    ('q36', 'V4', r'cl250_womd_eval_ledger_forward\REPORT_CL250.md', 9, '轉換產物', '用時 423.64 秒。'),
    ('q37', 'V4', r'cl250_womd_eval_ledger_forward\REPORT_CL250.md', 11, 'A4', '1,553.81 秒。'),
]
manifest_path, section_path = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
for p in (manifest_path, section_path):
    if p.exists():
        print('STOP: output exists: %s' % p)
        sys.exit(2)
manifest, section = [], []
for qid, prop, rel, number, start, end in SPECS:
    path = T5/rel
    line = path.read_text(encoding='utf-8').splitlines()[number - 1]
    i = line.index(start)
    j = line.index(end, i) + len(end)
    text = line[i:j]
    manifest.append(dict(id=qid, property=prop, file=rel, line=number, file_sha256=hashlib.sha256(path.read_bytes()).hexdigest(), text=text))
    section.append('- %s（%s）`%s` 第 %d 行：「%s」' % (qid, prop, rel.replace('\\', '/'), number, text))
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
section_path.write_text('\n'.join(section) + '\n', encoding='utf-8')
print('quotes: %d' % len(manifest))
