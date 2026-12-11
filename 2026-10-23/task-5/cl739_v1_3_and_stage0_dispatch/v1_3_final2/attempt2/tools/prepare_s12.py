from pathlib import Path
import hashlib
import base64
import tarfile
import difflib
import datetime
import io

root = Path(__file__).resolve().parents[1]
def put(path, data):
    with (root / path).open('xb') as f:
        f.write(data.encode('utf8') if isinstance(data, str) else data)
def sha(p):
    return hashlib.sha256((root / p).read_bytes()).hexdigest()

s = (root/'remote/run_final.sh').read_text()
s = s.replace('code_final', 's12_final2b/code').replace('$R/tools_final', '$R/tools_final:$R/s12_final2b/tools')
s = s.replace('$R/logs/', '$R/s12_final2b/logs/').replace('tmp_final', 's12_final2b/tmp').replace('s11_final_', 's12_final2b_')
s = s[:s.index('for p in "s07_r2_P')] + '''wait "$test_pid" || exit 4
for p in G P; do
  $PY -I -B $R/s12_final2b/tools/check_s12_identity.py $R/runs/s07_r2_$p $R/runs/s11_final_$p $R/runs/s12_final2b_$p || exit 5
done
st end
'''
s = s.replace('st "tests_rc=$?" ) &', '''rc=$?
  st "tests_rc=$rc"
  [ "$rc" = 0 ] || exit 2
  env CUDA_VISIBLE_DEVICES= CL162_INPUTS=$R/s12_final2b/code/inputs S12_BASE=$R/code_final PYTHONPATH=$R/s12_final2b/tools nice -n 19 $PY -B -m unittest -v test_s12_faults > $R/s12_final2b/logs/faults.log 2>&1
  rc=$?
  st "faults_rc=$rc"
  exit "$rc" ) &
test_pid=$!''')
s = s.replace('st "$3_rc=$?"', 'rc=$?; st "$3_rc=$rc"; return "$rc"').replace('card $3"; return;', 'card $3"; return 3;')
s = s.replace('ident P_del del s12_final2b_P\n', 'ident P_del del s12_final2b_P || exit 6\n').replace('ident G_direct main s12_final2b_G\n','ident G_direct main s12_final2b_G || exit 6\n')
put('remote/run_s12_final2b.sh',s)
tarname = 'V1_3_PACKAGE_CL739_final2.tar'
code_sha = sha(tarname)
names = [tarname, 'remote/run_s12_final2b.sh','tools/test_s12_faults.py','tools/s12_fault.py','tools/check_s12_identity.py']
d = (root/'remote/s12_preflight.sh').read_text() + '''
test "$(sha256sum code_final.tar | cut -c1-64)" = "dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48"
test "$(sha256sum inputs/object_ids_cache.json | cut -c1-64)" = "35bab3659f8071a60833bd5f23f24d320f1d9fdbd98150aa2a3a868e6362ceb2"
test "$(sha256sum tools_final/test_cl739_supp11_p34.py | cut -c1-64)" = "c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd"
test "$(df -B1 --output=avail . | tail -1)" -ge 50000000000
mkdir s12_final2b
cd s12_final2b
mkdir code tools logs
'''
for n in names:
    dst = n.removeprefix('remote/')
    d += "echo '"+base64.b64encode((root/n).read_bytes()).decode()+"' | base64 -d > "+dst+"\n"
    d += "echo '"+sha(n)+"  "+dst+"' | sha256sum -c -\n"
d += 'tar -xf '+tarname+' -C code\nnohup setsid sh run_s12_final2b.sh </dev/null >logs/launch.log 2>&1 &\necho $! > run.pid\ncat run.pid\n'
put('remote/deploy_s12_final2b.sh',d)
src = (root/'FREEZE_RECORD_v1_3.md').read_bytes().decode()
start = src.index('- **本记录')
end = src.index('- 下面是候选', start)
head = f'''- **本记录（FREEZE_RECORD_v1_3_r2.md，未签）取代 FREEZE_RECORD_v1_3.md（8a1c184d…）。** 依据补充 12（bfbf490f…）。
  - 最终部署包第二版（第二次构建）V1_3_PACKAGE_CL739_final2.tar，SHA-256 {code_sha}。目录 v1_3_final2/code/，逐文件摘要 V1_3_FINAL2_FILE_SHA.txt。
  - 对前版 dc4a9af0…，仅 cl162/s07_watchdog.py 的超时处置与 cl162/run_planted.py 的两份 05 文件发布方式有改动。其余 47 个文件相同，含 07 冻结候选（cc02811c…）。差异见 records/final2_vs_final.diff。
  - 旧版 241 记录见 DELIVERY_SUPP11_CL739.md。第二版的验收状态以补充 12 的独立运行记录为准。待负责人签字与时间戳推送。
'''
a = src.index('   - 到时限时')
z = src.index('   - 看门狗以',a)
watch = '''   - final2 到时限时，后台线程尝试写完整临时记录并以硬链接发布。主线程最多等 15 s 即向组进程发 SIGKILL（Windows 使用 TerminateProcess），写入报错或阻塞都不妨碍发送。随后最多等 30 s 观察管道关闭；已确认关闭且已成功发布自己的记录时，核对归属并原子更新 watchdog_parent_gone。
   - 屏蔽可捕获信号不影响 SIGKILL。若组进程处于不可中断 I/O，SIGKILL 要等那次 I/O 返回才生效。写不出记录时按 07 第 3 节第 9 项记读数缺失。
   - DONE.json、MANIFEST.json 分别在同目录写完临时文件后原子替换。清单列入先发布的 DONE.json；两次发布之间退出会留下有效 DONE.json 而缺清单，须据文件存在性标出。
'''
draft = src[:start]+head+src[end:a]+watch+src[z:]
draft = draft.replace('3. **超时记录在组进程退出时已经存在**','3. **r5 的正常存储回归证据；final2 只在有界等待内尽力发布**')
put('FREEZE_RECORD_v1_3_r2.md',draft)
put('records/FREEZE_RECORD_v1_3_r2.diff',''.join(difflib.unified_diff(src.splitlines(True),draft.splitlines(True),'v1_3','v1_3_r2')))
