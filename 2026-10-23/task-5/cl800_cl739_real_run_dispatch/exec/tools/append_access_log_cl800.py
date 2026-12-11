"""CL800 tool: appends one entry to the development truth access log (path from
T5\\cl635_skills_release_active\\ENVIRONMENT.md).  Append only: records the length and SHA-256 before, appends,
re-reads and checks that the earlier bytes are unchanged (exits 1 if not; never rewrites).  Every value in the text is
computed here (clock, file digests) or passed as an SSH record number.
modes:
  pre  STEP1_SSH STEP2_SSH      the "开始前登记" entry (dispatch r2 section 3 step 2 item 4)
  text FILE                     appends the UTF-8 text of FILE verbatim (later "读后登记" lines, built by other tools)
usage: python -I -B append_access_log_cl800.py T5_ROOT MODE ARGS..."""
import datetime
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
T5, mode = sys.argv[1:3]
env = open(os.path.join(T5, 'cl635_skills_release_active', 'ENVIRONMENT.md'), encoding='utf-8').read()
rel = [ln.split('`')[1] for ln in env.splitlines() if ln.startswith('- Development truth access log:')]
assert len(rel) == 1, rel
LOG = os.path.join(T5, rel[0].replace('T5\\', '', 1).replace('\\', os.sep))
DD = os.path.join(T5, 'cl800_cl739_real_run_dispatch')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


if mode == 'pre':
    s1, s2 = sys.argv[3:5]
    u = json.load(open(os.path.join(DD, 'UNLOCK_CL739_PLANTED_v1.json'), encoding='utf-8'))
    now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    text = (
        '\n## CL800：植入信号对照真实运行（v1.3 final2；补充说明 05、07）——开始前登记\n\n'
        '- 时间：%s（本机时钟，登记时读取）。任务 CL800，派发 `T5\\cl800_cl739_real_run_dispatch\\PROMPT_CL800_CL739_REAL_RUN_r2.md`'
        '（`3428ad0d7f126164df68eff4739f80cd349966e7344759fb0410a74e74066951`）。\n'
        '- 读取方：`cl162.run_planted`（经 `cl162.driver_planted`），final2 包（`4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a`）；主机 241。\n'
        '- 运行根目录：`/home/thsxw/cl131/planted_signal_cl739/real_v13/run`。\n'
        '- 读取对象：真实标签表 `/home/thsxw/cl131/cl183_seed1/table_real/`，表头 `HEADER.json` SHA `%s`（第 1 步在 241 上重算相符，ssh_log #%s）。\n'
        '- 解锁文件：`real_v13/UNLOCK_CL739_PLANTED_v1.json`，SHA `%s`（审查方签发，原样复制，复制后在 241 上核对，ssh_log #%s）。\n'
        '- 驱动配置：`real_v13/driver_real.json`，SHA `%s`。\n'
        '- 目的：植入信号对照真实运行（补充说明 05、07）。\n'
        '- 计数：每一组的每一次尝试各经解锁读一次真实表；各次尝试在运行中按“读后登记”逐行记入本条之下。\n'
        '- 状态：部署完成，尚未启动；启动要负责人在执行会话里回“开始”。\n'
    ) % (now, u['label_header_sha256'], s1, sha(os.path.join(DD, 'UNLOCK_CL739_PLANTED_v1.json')), s2,
         sha(os.path.join(DD, 'exec', 'remote', 'driver_real.json')))
elif mode == 'text':
    text = open(sys.argv[3], encoding='utf-8').read()
else:
    sys.exit('unknown mode')

before = open(LOG, 'rb').read()
print('LOG %s' % LOG)
print('BEFORE bytes=%d sha256=%s ends_with_newline=%s' % (len(before), hashlib.sha256(before).hexdigest(),
                                                          before.endswith(b'\n')))
if not before.endswith(b'\n'):
    sys.exit('log does not end with a newline; not appending')
with open(LOG, 'ab') as f:
    f.write(text.encode('utf-8'))
after = open(LOG, 'rb').read()
ok = after[:len(before)] == before
print('AFTER bytes=%d sha256=%s prefix_unchanged=%s' % (len(after), hashlib.sha256(after).hexdigest(), ok))
print('APPENDED_sha256 %s' % hashlib.sha256(text.encode('utf-8')).hexdigest())
print('APPENDED_TEXT_BEGIN')
print(text, end='')
print('APPENDED_TEXT_END')
sys.exit(0 if ok else 1)
