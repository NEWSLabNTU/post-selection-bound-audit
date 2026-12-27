"""Append the SUPP01 section 4 pointer note (补记) to the shared WOMD access log, once (research 11, 2026-12-23).
Checks the log's current SHA-256 and trailing newline first, refuses if the note's heading is already present, appends
UTF-8 text with LF line ends in append mode, fsyncs, and prints the old and new digests and byte counts.
The time in the heading comes from the clock at append time.  No server contact; no label opened.
usage: python -I -B append_first_read_pointers.py"""
import datetime
import hashlib
import os
from pathlib import Path

LOG = Path(r'D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md')
BEFORE = '86b8315ed5861efe17fc89ae675ec295a9c6dedd9855116a949ce791db3781db'
MARK = '## 补记：三次 WOMD 首读的访问记录所在'

BODY = """
{mark}（科研（11），{now}）

这是补记，不是一次新的访问。本条只指出已做的三次 WOMD 首读各自的访问记录放在哪里；写本条时没有开标签，没有连服务器，只读了本机的记录。依据：`T5\\cl1338_ndp_t1_prep\\SUPP01_NDP_T1_RUNTIME_20261223.md`（b26f3df4752b300329d3b2853d709765dfd2319fcd4723559bc126192f38d626）第四节。本日志在这之前只记了输入构建、摘要计算和 CL1005 多对象单次读。

1. **AutoBot WOMD 正式首读（CL436，formal_dev35_evo20，12-06 完成）。** 241 上每颗一件访问记录，各记 1 次：
   - `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/run/ACCESS_20261006.jsonl`，583b711a652468605d637b25d89414f8b990d3b685fc6ca4ca62aa89b527b1ce，00:37:38；
   - `…/run-root/run/ACCESS_20261007.jsonl`，57ca2f3b78b8100242d9612ac05f58fd91104965b5d1fb84f96952b6a89dab3e，03:30:48；
   - `…/run-root/run/ACCESS_20261008.jsonl`，2e7f6bfdc4e88c28a3db53fd9863da32f6785f7490d7b56289abf994e7f0728b，05:53:40。

   控制登记在同一任务根下的 `control/ADMISSION.jsonl`。本机的终态回执是 `T5\\cl436_womd_reader_implementation\\s12\\records\\cl436_formal_presign\\FORMAL_TERMINAL_241.json`（200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43），报告是同目录的 `REPORT_CL436_FORMAL_TERMINAL_241.md`（7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a），第 30–36 行。

2. **Wayformer WOMD 首读（WF-MAIN-CL1313-a01）。** 241 上每颗的目录是 `/home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-0{{6,7,8}}-a01/`，里面有：
   - `prelog.json`：开标签前的访问票据；
   - `transaction.json`；
   - `commit.json`：其中 `reservation` 一栏是 prelog.json 的摘要；
   - `wait.json` 和 `exit.json`。

   整轮五段的退出记在 `/home/thsxw/WF-MAIN-CL1313-a01/internal.json`。写入和核对这些文件的代码是 `T5\\cl1328_keyan10\\wf\\cpu28\\wf24\\WF21_tree.zip`（eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871）里的 `wf16/supervisor.py`（c1b514e447715e96f999944c351185a6076f70856f5d5f43b6f002c5a4554f94），第 108–129 行和第 210 行。收表时的只读核查在 2026-12-18 20:08，见 `T5\\cl_mainline_next_after1328_20261218\\CLOSE241.txt`（e691d472af469beb7e97d1032d869298a5a228003f1dff3cebe5a1facfbc590f）和 `WF_SUMMARY_ONLY.txt`（75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964）。本机点名目录里没有这几件的逐件摘要。

3. **DenseTNT WOMD T1 首读（DenseTNT_CL1330_T1）。** 241 上的访问记录在 `/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/reader-journal/`：
   - 每颗读前写 `reserve-<颗>`，读后写 `closed-<颗>`，每件都带同名的 `.done` 目录；
   - 整读结束时写 `complete`；
   - 同一根目录下的 `journal/` 是受理日志。

   写入代码我看的是本机副本，没有和 241 上的运行副本逐字比对：`T5\\cl1329_keyan11\\dense_t1_sum\\join_supp\\code241\\` 下的
   - `worker24.py`（758a3cc314b2ce863f9bab6e84d8f7dd8a7e917b71f30c137d8c802470700f40），第 141 行和第 151 行；
   - `provider24.py`（17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709），第 176–204 行；
   - `registrar24.py`（45f4110fb50b269e19a414a6cfe2342debe140025fec8f2cd94500ee62ab7c03），第 84–87 行。

   本机点名目录里没有这些文件的摘要。这条线归分出来的会话，数值不出受限账户。

MTR WOMD 和 NDPNet WOMD 的首读负责人没有批，还没有做，所以没有记录。
"""


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    raw = LOG.read_bytes()
    if sha(raw) != BEFORE:
        raise SystemExit('HOLD log digest %s, expected %s' % (sha(raw), BEFORE))
    if not raw.endswith(b'\n') or raw.endswith(b'\r\n'):
        raise SystemExit('HOLD log does not end with a single LF')
    if MARK.encode('utf-8') in raw:
        raise SystemExit('HOLD note already present')
    now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    add = BODY.format(mark=MARK, now=now).encode('utf-8')
    if b'\r' in add:
        raise SystemExit('HOLD CR in note')
    with LOG.open('ab') as fd:
        fd.write(add)
        fd.flush()
        os.fsync(fd.fileno())
    after = LOG.read_bytes()
    if after != raw + add:
        raise SystemExit('HOLD readback differs')
    print('time', now)
    print('before', BEFORE, len(raw))
    print('added_bytes', len(add), sha(add))
    print('after', sha(after), len(after))


if __name__ == '__main__':
    main()
