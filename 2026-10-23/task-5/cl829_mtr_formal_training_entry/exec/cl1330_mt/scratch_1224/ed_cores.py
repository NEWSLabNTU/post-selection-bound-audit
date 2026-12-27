from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
W='9,10,12,13,14,19,20,23'
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
head='nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader\n'
for n in ('dress/w18_night241.sh','dress/f04_fetch_dress.sh'):
    edit(n,(head,head+f'taskset -pc {W} $$ > /dev/null      # owner 12-24: my cores on 241\n'))
edit('WATCH_MTR_WOMD_FIRST_READ_20261224.md',
 ('```\nP() {',f'```\ntaskset -pc {W} $$\nP() {{'),
 ('**每给一条，先看 `parent.txt` 的末尾**',f'第一句把这个 tmux 窗口绑到我这边的八个核，后面从这里起的都跟着它 [N01]。NDPNet 首读固定用 8、11、15、16、17、18、21、22 号核，S5 在 0、1、3 号核，都不去占。查看脚本和回话脚本也一样，命令前面加 `taskset -c {W}`。起跑以后看一次父进程和这一颗的 `taskset -cp`，不对就报。\n\n**每给一条，先看 `parent.txt` 的末尾**'))
edit('DRAFT_DELIVERY_20261224.md',
 ('00:26 起，我的程序都挪到 8 到 23 号核。','00:26 起，我的程序都挪到 8 到 23 号核。12-24 10:51 按您的话再改绑到 9、10、12、13、14、19、20、23 号核，把其余八个让给 NDPNet 首读；13 个进程逐个读回都对，没有重启 [C57]。'),
 ('这两个脚本不在程序文件夹里，不影响预跑。','这两个脚本不在程序文件夹里，不影响预跑。走完以后，看守说明只加了绑核那几句，别的没有动。'))
edit('make_delivery42.py',("C47=('line', SITE / 'b10_watch.txt', 'checks=25 failed=0')","C47=('line', SITE / 'b10_watch.txt', 'checks=25 failed=0'), C57=('line', R / 'dress/c03_cores_look241.txt', \"344611's current affinity list: 9,10,12-14,19,20,23\")"))
F=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory')
p=F/'mtr-womd-codex-seat-takeover-20261222.md'; t=p.read_text('utf-8')
t+='''- **241 cores (owner 12-24 ~10:49):** NDPNet's first read has 8,11,15,16,17,18,21,22; S5 is on 0,1,3; MY processes only on 9,10,12,13,14,19,20,23 (new ones: `taskset -pc 9,10,12,13,14,19,20,23 $$` as the line after nvidia-smi). All 13 running ones rebound 10:51 and read back (R\\\\dress\\\\c02/c03_cores*.txt). The old "8-23" in earlier scripts (chain241*, x02_start_b*, w12, w17) must be changed in any copy made from them.
- 10:51: the pass has read ~293 GB per seed, held at 3 MB/s because S5 needs the disk.
'''
p.write_text(t,'utf-8',newline='\n')
q=F/'MEMORY.md'; m=q.read_text('utf-8'); a='CURRENT 12-24 09:16, read the LAST TWO blocks'; assert m.count(a)==1
q.write_text(m.replace(a,'CURRENT 12-24 10:55, read the LAST TWO blocks (my cores on 241: 9,10,12,13,14,19,20,23 only)'),'utf-8',newline='\n'); print('memory ok')
