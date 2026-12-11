"""Write records/MEMBER_ACCEPT_20261006.md (supplement 03 item 2, with the rule-12 scan) and its checksum list.

Every digest, count and call number is read here.  Comparisons fixed before the run; any difference -> exit 1, nothing
is written:
  1 supplement 03 has the digest given with it (argument);     2 its embedded discipline == the v2 file;
  3 both server paths are regular files with one link;         4 refused tar entries == names listed twice, all self-links;
  5 both fetch lists hold the same distinct names;             6 one upper-case ACCEPT line in the searched code, the writer;
  7 receipt: tar copy == local copy == archive row;            8 the fetch instance was overwritten: call 1408 bytes != call
    1409 bytes, the file now == 1409, the saved request == 1408;
  9 the launcher was waiting in the state reading;            10 the final scan compared digests with none different.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
D = W.parent
T5 = D.parent
R = W / 'records'
C494 = T5 / 'cl494_executor_violations'


def h(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    return h(p.read_bytes())


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


sup, v2 = C494 / 'PROMPT_CL308_W2_SUPPLEMENT_03.md', C494 / 'DISPATCH_CHECK_DISCIPLINE_v2.md'
MARK = '**核对纪律（必须遵守）**'
stat, tar = text(R / 'MEMBER_STAT_OUTPUT.txt'), text(R / 'MEMBER_SAVED_TAR_OUTPUT.txt')
search, state = text(R / 'MEMBER_CODE_SEARCH_OUTPUT.txt'), text(R / 'MEMBER_STATE_OUTPUT.txt')
scan = text(R / 'COMMAND_SCAN_S03_FINAL_OUTPUT.txt')
first = tar.split('## ssh_log 1409')[0]
refused = re.findall(r"#\d+ (\S+) type=hard-link entry linkname='([^']+)'", first)
twice = re.findall(r"\('([^']+)', 2\)", first)
n_refused = int(re.search(r'refused by the rule of fetch\.py (\d+)', first).group(1))
tar_sha = re.search(r'ACCEPT_20261006\.json type=regular .* sha256=([0-9a-f]{64}) remote_sha256sum=same', first).group(1)
local = D / 'wave1/fetched/final/gates/ACCEPT_20261006.json'
row = [x for x in json.loads(text(R / 'ARCHIVE_WAVE1.json'))['gates_wave1'] if x['file'] == 'ACCEPT_20261006.json'][0]
code_hits = [x for x in search.split('\n') if re.match(r'\s+\d+ ', x) and 'ACCEPT' in x]
calls = {}
for x in text(D / 'wave1/records/ssh_calls.jsonl').split('\n'):
    if x.strip():
        c = json.loads(x)
        if c.get('ssh_log_n') in (1408, 1409):
            calls[c['ssh_log_n']] = c['script_sha256']
inst = D / 'wave1/ssh/s06_fetch_final.sh'
req = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/1408_10.4.42.241/request.txt').read_bytes().replace(b'\r\n', b'\n')
cnt = json.loads(scan.split('## counts ', 1)[1].split('\n', 1)[0])

checks = [
    ('1 supplement 03 digest', sha(sup) == sys.argv[1]),
    ('2 embedded discipline == v2 file', text(sup)[text(sup).index(MARK):].strip() == text(v2)[text(v2).index(MARK):].strip()),
    ('3 regular files, one link, twice', stat.count('regular file') == 2 and stat.count('Links: 1') == 2),
    ('4 refused == named twice, self-links',
     n_refused == len(refused) and sorted(a for a, _ in refused) == sorted(twice) and all(a == b for a, b in refused)),
    ('5 same distinct names in both lists',
     'in the first list, not in the second []' in tar and 'in the second list, not in the first []' in tar),
    ('6 one ACCEPT line in code, the writer', len(code_hits) == 1 and "wjson('ACCEPT_%s.json'" in code_hits[0]),
    ('7 receipt tar == local == archive row', tar_sha == sha(local) == row['archived_sha256'] == row['source_sha256']),
    ('8 fetch instance overwritten as described',
     calls[1408] != calls[1409] and sha(inst) == calls[1409] and h(req) == calls[1408]),
    ('9 launcher waiting',
     'no DECISION.json' in state and 'plan_W2B absent' in state and re.search(r'^\s*445757\s+1\s', state, re.M) is not None),
    ('10 final scan, no digest differs', cnt['6:different'] == 0 and cnt['6:compared'] > 0)]
for name, ok in checks:
    print('PASS' if ok else 'DIFFERENT', name)
if not all(ok for _, ok in checks):
    print('STOP: nothing written')
    sys.exit(1)

seals = sorted(D.rglob('SHA256SUMS_CL308_WAVE1_RESUME4.txt'))
sealed = text(seals[0]) if seals else ''
logf = D / 'wave1/records/ssh_calls.jsonl'
v = dict(
    now=datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), sup=sha(sup), v2=sha(v2),
    stat_no=re.findall(r'\[ssh_log\] #(\d+)', stat)[-1], state_no=re.findall(r'\[ssh_log\] #(\d+)', state)[-1],
    state_at=re.search(r'^now (\S{19})', state, re.M).group(1),
    k=re.search(r'K done lines: (\d+)', state).group(1), n=n_refused,
    names='、'.join('`%s`' % a for a, _ in refused),
    listed=re.search(r'fetch list entries (\d+) distinct (\d+)', first).groups(), acc=tar_sha,
    gpu=sha(D / 'wave1/code/cl308_gpu.py'), common=sha(D / 'wave1/code/cl308_common.py'),
    consumer=sha(D / 'wave1/code/cl308_consumer.py'),
    receipts=sha(T5 / 'cl436_womd_reader_implementation/code/womdr/receipts.py'),
    fetch=sha(D / 'wave1/ssh/fetch.py'), old=calls[1408], new=calls[1409],
    inseal='是' if calls[1409] in sealed else '否',
    logseal='仍相同' if sha(logf) in sealed else '已不相同',
    total=re.search(r'tool calls (\d+)', scan).group(1), window=re.search(r'window (\S+) to (\S+)', scan).groups(),
    compared=cnt['6:compared'], sed=cnt.get('1:OVERWRITE', 0), scan=scan.rstrip('\n'))
v['entries'], v['distinct'] = v.pop('listed')
v['w0'], v['w1'] = v.pop('window')

body = '''# 成员 `gates/ACCEPT_20261006.json`：10:33:05 那次取回为什么被拒绝

写于 %(now)s（+08:00，脚本读时钟）。依据补充 03（`%(sup)s`）第 2 项；核对纪律 v2（`%(v2)s`）自本次起适用。摘要、计数与调用号由 `wave2/supp03/make_member_record.py` 读出。

## 结论

1. **它在 241 上是普通文件，不是链接，也不是目录。** 现行路径与归档副本都是 `regular file`、`Links: 1`。
2. **被拒绝的是 tar 流里第二次出现的同名条目。** 该条目类型是“硬链接条目”，指向同一个名字自身，长度 0。`fetch.py` 第 22 行要求 `isfile()`，所以拒绝。
3. **重复是我造成的。** 我传给 `fetch.py` 的附加清单重复了模板第 8 行已有的名字。
4. **读取路径：** 在查过的代码里，接收回执只由 `cl308_gpu.py` 写出，没有代码按这个名字读它。

是否影响第一波的接收记录，由审查方判断。本文不作判断。

## 1. 它是什么、指向哪里

一次只读调用（SSH #%(stat_no)s，只有 `stat` 与 `ls -l`，不跟随链接）：

| 路径（`work/` 下） | 类型 | 链接数 | 指向 |
|---|---|---|---|
| `gates/ACCEPT_20261006.json` | 普通文件 | 1 | 无 |
| `gates_wave1/ACCEPT_20261006.json` | 普通文件，只读 | 1 | 无 |

10:33 那两次调用自己打印的 `ls -la` 也是 `-rw-r--r--`、链接数 1。

## 2. 为什么拒绝

来源是当时实际收到、仍保存在 SSH 日志 #1408 里的 tar 字节。只在内存中读取，没有解包、没有重取。

- 取回清单有 %(entries)s 项，其中不同的名字 %(distinct)s 个。
- 被该规则拒绝的条目有 %(n)s 个，恰好是出现两次的名字，每个都指向自身：%(names)s。
- `fetch.py`（`%(fetch)s`）遇到第一个就退出，所以只报了 `gates/ACCEPT_20261006.json` 一个。
- 同名普通条目的内容 `%(acc)s`，等于当时 241 上的 `sha256sum`、现在本机取回的副本、`ARCHIVE_WAVE1.json` 里的归档行与来源行。
- “GNU tar 把重复给出的同一文件写成硬链接条目”是对机制的推断，没有另做复现。条目类型、名字与指向是读出来的事实。
- 退出发生在第 24 行解包之前、第 19 行建目录之后。由代码推断，目录因此是空的。

10:33:26 的第二次取回（#1409）去掉了重复的参数。两次的不同名字集合相同，**没有去掉这个成员**，这一点与纪律 v2 起因段的描述不同。但当时没有查明原因就改参数重取，仍是绕过。

## 3. `GATE_ACCEPT` 与读取器会不会把它当普通文件读

- **`GATE_ACCEPT`：** 查过的代码里没有这个名字。接收回执叫 `ACCEPT_<seed>.json`。
- **写：** `cl308_gpu.py`（`%(gpu)s`）第 616 行，经 `cl308_common.py`（`%(common)s`）第 192–204 行先写临时文件再改名，产生普通文件。
- **接收程序：** `cl308_consumer.py`（`%(consumer)s`）第 23–121 行的 `accept` 读封存回执、清单、身份表、账本、索引与分片，不读 `ACCEPT_*`。它用普通 `open`，不检查文件类型，若遇到链接会跟随。
- **读取器：** CL436 现行 `receipts.py`（`%(receipts)s`）第 15–17 行要求的回执里有封存，没有接收。第 48、102 行用 `os.path.isfile` 加摘要核对，会跟随符号链接、不区分硬链接。若有配置把本文件的路径绑给它，会当普通文件读。
- **归档：** `s62_w2_archive.sh` 按内容算摘要并用 `cp -p` 复制，也当普通文件处理。

**代码核对的范围：** `wave1/code` 16 个、`wave2_plan/proposed` 3 个、CL436 现行 `womdr` 24 个文件，按文本搜索，并读了上面列出的段落。没有读完读取器全部代码，没有查 dev27/dev28、冻结清单与运行配置，也没有查其他任务的代码。

## 4. 查这件事时发现的另外两处写入

1. **`fetch.py` 在 10:33:26 覆盖了 `wave1/ssh/s06_fetch_final.sh`，以前没有披露。** 第 13 行是覆盖写。第一版 `%(old)s`，现在的文件是第二版 `%(new)s`（第二版的摘要是否在第一波封存清单里：%(inseal)s）。第一版的内容还在 SSH 日志 #1408 的 `request.txt`，归一换行后摘要相同。我不再使用 `fetch.py`，没有改它。
2. **已封存的 `wave1/records/ssh_calls.jsonl` 在 16:13:29 又被追加一行。** 来自 15:28 用第一波包装器启动的本机等待。文件与封存清单现在%(logseal)s。之后的等待都写第二波自己的日志。

## 5. 核对范围与原始输出

本文写出前比了 10 项，全部相同，列在 `make_member_record.py` 开头，输出在 `MEMBER_RECORD_CHECK_OUTPUT.txt`。

原始输出都在 `wave2/records/`：`MEMBER_STAT_OUTPUT.txt`、`MEMBER_SAVED_TAR_OUTPUT.txt`、`MEMBER_CODE_SEARCH_OUTPUT.txt`、`MEMBER_CODE_CONTEXT_OUTPUT.txt`、`MEMBER_PATHS_CODE_OUTPUT.txt`、`MEMBER_STATE_OUTPUT.txt`。各脚本运行前后的摘要在各输出的首尾。

两次取回只比了名字集合与这一个回执的内容，其余成员的内容没有比。`MEMBER_CODE_CONTEXT` 是对第一次搜索的补充（加上不分大小写），第一次的脚本与输出都保留。

## 6. 启动器

%(state_at)s（SSH #%(state_no)s）：进程 445757 在，`DECISION.json` 与 `plan_W2B.txt` 都不存在，K 有 %(k)s 行完成记录。启动器没有改动。补充 02 第 4 条不变。

## 7. 破坏性命令扫描（纪律 v2 第 12 条）

范围：%(w0)s 至 %(w1)s（UTC）本会话全部 %(total)s 次工具调用，起点早于补充 01 的交付；另扫命令点名的脚本与所调包装器的内容。不含本次扫描之后的调用，即本记录生成脚本的运行与收尾读取。

对原样输出的人工归类：

- `rm` 实际执行 0 处。命中的是注释、记忆文字与报告文字。
- `mv` 实际执行 0 处。命中的是启动器将来写判定文件时的改名。
- `kill` 实际执行 0 处。命中的是 `ssh_log.py` 的拒绝规则文字。
- 覆盖写 %(sed)s 处：都是对本会话记忆文件的 `sed -i`（15:58:34 一处，16:43:30 两处），不在任务目录，派发没有授权。此后不再这样写。
- 追加：记忆文件、SSH 调用日志，以及第 4 节第 2 项那一行已封存日志。
- 其余重定向写入是新文件：任务目录里的都带 `set -C`（不覆盖），另有一个临时目录里的脚本。
- 在这个窗口里，对已交付文件与核对脚本：重算 %(compared)s 个登记摘要，0 个不同。未登记在这些清单里的文件没有比。
- `s67` 等待脚本含有条件的 STOP 覆盖写，不再启动它。16:14 启动的那一次最迟约 17:00 自行结束。

原样输出（`COMMAND_SCAN_S03_FINAL_OUTPUT.txt`）：

````text
%(scan)s
````
''' % v
out = R / 'MEMBER_ACCEPT_20261006.md'
with open(out, 'xb') as f:
    f.write(body.encode('utf-8'))

files = [out] + sorted(p for p in (W / 'supp03').iterdir() if p.is_file())
files += sorted(p for p in R.glob('MEMBER_*OUTPUT.txt') if p.name != 'MEMBER_RECORD_CHECK_OUTPUT.txt')
files += sorted(R.glob('COMMAND_SCAN_S03_*'))
lst = R / 'SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt'
with open(lst, 'xb') as f:
    f.write(''.join('%s  %s\n' % (sha(p), p.relative_to(W).as_posix()) for p in files).encode('utf-8'))
print('written MEMBER_ACCEPT_20261006.md', sha(out))
print('written SHA256SUMS_CL308_W2_SUPPLEMENT_03.txt', sha(lst), 'files', len(files))
print('second-version fetch script in wave-1 seal list', v['inseal'], '; sealed call log vs seal list', v['logseal'])
