from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
p=R/'make_delivery42.py'; t=p.read_text('utf-8'); assert t.count('NATIVE')==1
p.write_text(t.replace("NATIVE","\"need(int(round(float(scene['metadata']['ts'][20])*1e6))==row['anchor_us'])\""),'utf-8',newline='\n')
p=R/'DRAFT_DELIVERY_20261224.md'; t=p.read_text('utf-8')
a="程序自己数的是 50 毫秒那一档，也是 24 窗 [C37]。"; assert t.count(a)==1
t=t.replace(a,a+"1 毫秒那一档，我更早用另一种读法数得 865 窗，差一窗；其余两档相同 [C34]。")
a="不参与编写的会话看了三轮，38 条发现"; assert t.count(a)==1
t=t.replace(a,"不参与编写的会话把脚本和搬过去的证据看了三轮，38 条发现")
p.write_text(t,'utf-8',newline='\n')
