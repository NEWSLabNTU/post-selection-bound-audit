import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = H + "/tools/build_report.py"; s = open(p, encoding="utf-8").read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
r('''dec = re.findall(r"(?<![\\d.])\\d*\\.\\d+", e["results"])''', '''plain = re.sub(r"（[^）]*行 [^）]*）", "", e["results"]); dec = re.findall(r"(?<![\\d.])\\d*\\.\\d+", plain) or re.findall(r"(?<![\\d,])\\d{3,}(?![\\d,])", plain)''')
r('''nv.append((u, no[u], sorted(set(re.findall(r"\\d+\\.\\d+", e["results"])))))''', '''nums = sorted(set(re.findall(r"\\d+\\.\\d+", e["results"]))); nt = ""
    if nums: nv.append((u, no[u], nums)); nt = "[N%02d]" % (10 + len(nv))''')
r('''w("- 结果：%s [%s][N%02d]" % (e["results"], t, 10 + len(nv)))''', '''w("- 结果：%s [%s]%s" % (e["results"], t, nt))''')
r('''**用脚本扫过主会话和 30 个子代理的全部命令：没有连接服务器，没有安装，没有删除或移动文件，没有停止进程 [C13]。"''', '''**用脚本扫过主会话和 30 个子代理的全部命令 [C13]。没有连接服务器，没有安装，没有移动文件，没有停止进程 [C13]。删除有一处：主会话在 23:44:18 删掉自己刚生成、还没有发出去的阅读任务书 `out2\\\\records\\\\briefs\\\\read_*.md`，随即重新生成 [C13]。扫描里另一处 `rm` 是首次交付收尾时删自己的两份草稿，被会话记录重放到了补充件到达的时刻 [C13]。"''')
open(p, "w", encoding="utf-8", newline="\n").write(s)
