"""Append auditable local hash tables; never executes reviewed code or reads data arrays."""
import hashlib
import json
import re
from audit_local import BASE, OUT, LOG, read

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

# First detect changes to every already recorded input, rather than silently replacing its hash.
before = json.loads(LOG.read_text('utf-8'))
changed = [p for p, meta in before.items() if sha(BASE / p) != meta['sha256']]
if changed:
    raise RuntimeError('Recorded files changed: ' + repr(changed))

extra = []
def check(path, expected, citation):
    read(path)
    actual = sha(BASE / path)
    extra.append(dict(path=path, expected=expected, actual=actual, match=actual == expected, citation=citation))

for folder, filename, manifest in [
    ('cl168_cross_seed_s2_s3', 'cl168_cross.py', 'SHA256SUMS_CL168.txt'),
    ('cl169_seed3_posthoc_replication', 'cl169_store.py', 'SHA256SUMS_CL169.txt'),
    ('cl172_additivity_and_cheap_estimators', 'cl172_run.py', 'SHA256SUMS_CL172.txt'),
]:
    listing = read(folder + '/' + manifest)
    found = [line.split()[0] for line in listing.splitlines()
             if re.match(r'^[0-9a-f]{64}\s', line) and line.split()[-1].replace('\\', '/').split('/')[-1] == filename]
    found = sorted(set(found))
    if len(found) != 1:
        raise RuntimeError((filename, found))
    check(folder + '/' + filename, found[0], folder + '/' + manifest)

for filename, expected in [
    ('convert.py', '42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233'),
    ('assemble.py', 'abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1'),
    ('common.py', '429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50'),
]:
    check('cl173_label_converter/code/cl173/' + filename, expected, 'cl173_label_converter/CONVERTER_BINDING.md')
check('readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml',
      'df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82', 'C1/C2/C3 method_yaml')
assert all(x['match'] for x in extra)
(OUT / 'EXTRA_SHA_CHECKS.json').write_text(json.dumps(extra, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
read('cl185_seed1_consistency_review/EXTRA_SHA_CHECKS.json')

bindings = json.loads(read('cl185_seed1_consistency_review/BINDING_COMPARISON.json'))
data = json.loads(read('cl185_seed1_consistency_review/DATA_BINDING_CHECKS.json'))
refs = json.loads(read('cl185_seed1_consistency_review/REFERENCE_SHA_CHECKS.json'))
entries = json.loads(read('cl185_seed1_consistency_review/ENTRY_BINDING_CHECKS.json'))
assert all(x['match'] for x in refs)
assert len(entries) == 39 and all(x['ok'] for x in entries)
assert data['sum_n'] == 705832 and data['verify_139_241_identical']
assert len(data['rows']) == 20
assert all(all(r['three_launch_bindings_match'].values()) and r['transfer_catalog_match']
           and r['verify_139_241_ok'] and r['equivalence_pass']
           and all(e['sha_matches_table'] for e in r['evidence']) for r in data['rows'])

lines = ['### 7.1 草稿显式 SHA 与间接代码绑定核对', '',
         '显式引用12项、间接清单/转换器/配置7项均匹配。缩写SHA只按明确给出的前缀/后缀核对，不把它当完整64位；下表给出本机完整值。服务器上的H5、checkpoint及大型结果仅引用已有核验记录，没有声称本次重算其SHA。', '',
         '| 文件 | 引用值 | 本机 SHA-256 | 结果 |', '|---|---|---|---|']
for r in refs + extra:
    lines.append('| `' + r['path'] + '` | `' + r['expected'] + '` | `' + r['actual'] + '` | 乙，相符 |')

for key, title in [('bound_source_sha256', '7.2 三颗种子共同的模型/配置源码绑定'),
                   ('bound_import_sha256', '7.3 三颗种子共同的依赖源码绑定')]:
    vals = bindings['config_common'][key]
    lines += ['', '### ' + title, '',
              '来源为C1、C2、C3的同名字段，逐项相等；表中SHA是三次共同声明并由入口核验的绑定值。这里没有将依赖入口文件的SHA扩大解释为全部二进制库相同。', '',
              '| 绑定文件 | 种子1 = 种子2 = 种子3：SHA-256 | 判定 |', '|---|---|---|']
    for name, value in sorted(vals.items()):
        lines.append('| `' + name + '` | `' + value + '` | 乙 |')

lines += ['', '### 7.4 全部入口源码的差异覆盖', '',
          '| 文件 | rev10→rev11 | rev11→rev12 | 本次实际分类 |', '|---|---|---|---|']
roots = ['cl98_server_test_d0_tools/cl99_formal/rev10/src', 'cl117_port_entry/rev11/src', 'cl123_seed2_139_prep/rev12/src']
log = json.loads(LOG.read_text('utf-8'))
names = sorted(p.name for p in (BASE / roots[0]).glob('*.py'))
assert len(names) == 18
for name in names:
    hashes = [log[r + '/' + name]['sha256'] for r in roots]
    lines.append('| `' + name + '` | ' + ('相同' if hashes[0] == hashes[1] else '改变，见§3逐处表')
                 + ' | ' + ('相同' if hashes[1] == hashes[2] else '改变，见§3逐处表') + ' | 乙（实际路径） |')

lines += ['', '### 7.5 20根旧/重排内容绑定与传输核验', '',
          '每行均满足：三次launch的root_id、重排H5 SHA、file_list SHA、计数相同；传输期望清单相同；139与241各两文件OK；逻辑等价记录通过，所引两份证据文件SHA匹配。完整布尔项见DATA_BINDING_CHECKS.json。旧SHA用于等价关系，三次正式训练都绑定重排SHA。判定均为乙。', '',
          '| root_id | 样本数 | 旧H5 SHA-256 | 三次共同重排H5 SHA-256 | 三次共同file_list SHA-256 |', '|---|---:|---|---|---|']
for r in data['rows']:
    lines.append('| `' + r['root_id'] + '` | ' + str(r['n']) + ' | `' + r['old_h5'] + '` | `' + r['new_h5'] + '` | `' + r['new_file_list'] + '` |')
lines += ['', '合计：705,832；20根；139与241核验记录各40/40通过，文本一致。']

# Register the audit code too, so directly inspected helper files have a reproducible hash.
for name in ('audit_local.py', 'compare_bindings.py', 'check_references.py', 'check_data_bindings.py', 'finalize_report.py'):
    read('cl185_seed1_consistency_review/' + name)
log = json.loads(LOG.read_text('utf-8'))
lines += ['', '## 8. 读过的文件清单（路径与完整SHA-256）', '',
          '以下路径均相对于 `D:\\Codex\\2026-10-23\\task-5\\`。清单含完整读入后只显示局部行的文件及本次核对产物，共 '
          + str(len(log)) + ' 个。未读取的原始H5、checkpoint、store或真值数组不在本清单。目录枚举不计为文件内容读取。', '',
          '目录外引用依据：冻结稿与补充说明6由CL182/183明确引用；FORMAL_RUN_APPLICATION_v2与T8 runner由CL107等已读报告引用；readonly_consumer_binding下的模型由SOURCE_AUDIT_C1_P1表定位，method YAML由该源树及C1–C3的method_yaml绑定定位。其余来源均在任务允许目录中。', '',
          '报告本身和READ_FILES.json是输出/索引，不自嵌SHA以避免递归；报告最终SHA另附于SHA256SUMS_CL185.txt及交付回复。', '',
          '| # | 路径（T5相对） | SHA-256 |', '|---:|---|---|']
for i, (path, meta) in enumerate(sorted(log.items()), 1):
    lines.append('| ' + str(i) + ' | `' + path + '` | `' + meta['sha256'] + '` |')
lines += ['', '本次核验结果：已记录文件重新读取校验无变动；任务文件首尾SHA相符；入口绑定39/39；显式引用12/12；附加绑定7/7；20根三次数据绑定一致、40份等价证据SHA相符、139/241各40/40通过。没有执行本文以外的实验或产出改进建议。', '']

report = OUT / 'REPORT_CL185.md'
body = report.read_text('utf-8').split('### 7.1 草稿显式 SHA 与间接代码绑定核对')[0]
report.write_text(body + '\n'.join(lines), encoding='utf-8')
outputs = ['REPORT_CL185.md', 'READ_FILES.json', 'BINDING_COMPARISON.json', 'ENTRY_BINDING_CHECKS.json',
           'ENTRY_DIFFS.diff', 'DATA_BINDING_CHECKS.json', 'REFERENCE_SHA_CHECKS.json', 'EXTRA_SHA_CHECKS.json',
           'audit_local.py', 'compare_bindings.py', 'check_references.py', 'check_data_bindings.py', 'finalize_report.py']
(OUT / 'SHA256SUMS_CL185.txt').write_text(''.join(sha(OUT / n) + '  ' + n + '\n' for n in outputs), encoding='utf-8')
print(json.dumps({'report_sha256': sha(report), 'report_bytes': report.stat().st_size,
                  'read_file_count': len(log), 'original_files_changed': changed,
                  'explicit_sha_checks': len(refs), 'additional_sha_checks': len(extra)}, ensure_ascii=False))
