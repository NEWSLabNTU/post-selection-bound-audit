from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
def edit(n,*ps):
    p=R/n; t=p.read_text('utf-8')
    for a,b in ps:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n'); print('ok',n)
edit('DRAFT_DELIVERY_20261224.md',
 ('绑核那一句确实管住了父进程和它起的那一颗，26 项都对 [C80]。','绑核那一句确实管住了父进程和它起的那一颗，26 项都对 [C80]。这是第二趟：头一趟 25 项对，新加的绑核那一项没过，量到的就是那八个核，是我的预期写错了写法（系统把 9、10 写成“9-10”）[C92]。改成按核号逐个比以后，用过了闸的说明原件重走。'),
 ('还有今早查看脚本测试里的一处 [C30]；','今早查看脚本测试里的一处 [C30]，中午绑核那一项的写法一处（见第六节）；'),
 ('我自己的预期写错三处：','我自己的预期写错的有：'))
edit('make_delivery42.py',("C80=('line', SITE / 'b11_watch.txt', 'checks=26 failed=0')","C80=('line', SITE / 'b12_watch.txt', 'checks=26 failed=0'), C92=('line', SITE / 'b11_watch.txt', \"observed ('9-10,12-14,19-20,23'\")"))
for a,b in (('site241/x02_start_b11.sh','site241/x02_start_b12.sh'),('../scratch_1224/z11_look_b11.sh','../scratch_1224/z12_look_b12.sh')):
    s=(R/a).read_text('utf-8'); assert 'b11' in s; (R/b).write_text(s.replace('b11','b12'),'utf-8',newline='\n')
