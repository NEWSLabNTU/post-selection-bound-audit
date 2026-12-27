from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
edit('make_draft42.py',
 ("good = all(x['below_a_hundredth'] is True for x in told) and free['science']['tolerance'] == WANT\n",
  "in_mm = lambda x: [1e3 * v if k == 'threshold_N6' else v for k, v in x['apart_mm'].items()]        # that threshold is a sum of 30 frames in metres (independent.py)\n"
  "good = all(x['below_a_hundredth'] is True and max(in_mm(x)) < WANT[0] / 100 and x['apart_feature'] < WANT[1] / 100 for x in told) and free['science']['tolerance'] == WANT\n"),
 ("print('all differences below a hundredth of the tolerance:', good,","print('all differences below a hundredth of the tolerance, each in mm:', good, '| largest in mm %.1e' % max(max(in_mm(x)) for x in told),"),
 ('The tolerances of the dispatch go in only if the three receipts','The tolerances of the dispatch go in only if every distance, the N6 threshold turned into mm, is below a hundredth, the three receipts'))
edit('WATCH_MTR_WOMD_FIRST_READ_20261224.md',
 ('下，目录只有本用户能进 [N01]：','下，目录权限 0700 [N01]：'),
 ('不对就报。\n\n**每给一条','不对就报。窗口不在了，就开新窗口，先把上面头两行再给一遍，用 `taskset -cp $$` 读回，对了再给别的命令。\n\n**每给一条'),
 ('之前先看五件事：\n\n','之前先看六件事：\n\n- 放行期还没有过，而且离到期还有富余；不够就先问负责人，不起。过了期 06 会被拒，不花标签，但要重签放行件、换运行目录、把免标签那一遍重跑 [C10]。\n'),
 ('不重启机器，不删任何文件。','不重启机器，不删任何文件。放行件里写到的文件夹，合并做完以前都不能挪、不能清，每次起跑都要重核，名字像用完了的也在内：`mtr_womd_first_read_4`、`mtr_womd_label_free_4`、`cl1341_mtr_ledgers_from139_20261223`。'))
edit('rehearsal/watch_try42.py',
 ("line, = re.findall(r'^P\\(\\) \\{.*\\}$', TEXT, re.M)        # as it stands in the instruction, the places filled\n",
  "line, = re.findall(r'^P\\(\\) \\{.*\\}$', TEXT, re.M)        # as it stands in the instruction, the places filled\nbind, = re.findall(r'^taskset -pc [0-9,]+ \\$\\$$', TEXT, re.M)   # the line before it, as it stands\n"),
 ("'-c', line + '\\nP \"$1\"', 'P', step]","'-c', bind + '\\n' + line + '\\nP \"$1\"', 'P', step]"),
 ("        time.sleep(.1)\n    rc, out = look(60)\n    check('06 asks about C","        time.sleep(.1)\n    if POSIX:\n        who = J(root / 'admin/START_20261006_01.json')['parent']\n        cores = lambda q: re.search(r'Cpus_allowed_list:\\s*(\\S+)', Path('/proc/%s/status' % q).read_text())[1]\n        kids = [q.name for q in Path('/proc').glob('[0-9]*') if (q / 'stat').exists() and (q / 'stat').read_text().rsplit(')', 1)[1].split()[1] == str(who)]\n        check('the parent and the step run on the cores of the first line', (cores(who), sorted({cores(q) for q in kids})), ('9,10,12-14,19,20,23', ['9,10,12-14,19,20,23']))\n    rc, out = look(60)\n    check('06 asks about C"))
