import re, shutil
from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final'); E=R/'records/edits'
def put(dst,t,*ps):
    for a,b in ps:
        assert t.count(a)==1,(dst.name,t.count(a),a[:70]); t=t.replace(a,b)
    dst.write_text(t,'utf-8',newline='\n'); print('ok',dst.name); return t
B=E/'before_recheck'; B.mkdir(exist_ok=True)
for n in ('DRAFT_DELIVERY_20261224.md','make_delivery42.py','make_page42.py'): shutil.copy2(R/n,B/n)
old=(E/'WATCH_SOURCE_20261224.md').read_text('utf-8')
new=put(E/'WATCH_SOURCE_20261224_r2.md',old,
 ('把免标签那一遍重跑 [C10]。\n','把免标签那一遍重跑 [C10]。**给 `P prelabel` 之前也先看一次：** 剩下的期限要盖得住这一遍（上次用了 9.28 小时）和起 06 之前的等待，不够就先不起，问负责人。\n'),
 ('最多隔半小时。\n','最多隔半小时。\n- **给了 `P all` 以后例外：** 07 的 `F_product` 封存以后也接着连看，不隔半小时，因为 07 一走完，08 自己就起 [C11]。一直看到 08 的 `F_product` 封存。\n'),
 ('等它自己走完，再看第三节。\n','等它自己走完，再看第三节。\n\n**免标签那一遍也一样：** 窗口没了，三个进程自己会走完。查看脚本还写着它们 `there` 时，不再给 `P prelabel`，那会另起三个 [C11]。都走完以后再给一次，它说 `already done`、`rc` 是 0，才往下。\n'))
blocks=lambda t: re.findall(r'^```\n(.*?)^```$',t,re.S|re.M)
a,b=blocks(old),blocks(new)
rep=['fenced blocks: %d and %d, characters %d and %d'%(len(a),len(b),sum(map(len,a)),sum(map(len,b))),'the commands are the same, character by character: %s'%(a==b)]
gone=[x for x in old.splitlines() if x not in new.splitlines()]; came=[x for x in new.splitlines() if x not in old.splitlines()]
rep+=['lines that went: %d'%len(gone)]+['- '+x for x in gone]+['lines that came: %d'%len(came)]+['+ '+x for x in came]
(R/'records/watch42/watch_r1_r2.txt').write_text('\n'.join(rep)+'\n','utf-8',newline='\n'); print('\n'.join(rep))
put(R/'DRAFT_DELIVERY_20261224.md',(R/'DRAFT_DELIVERY_20261224.md').read_text('utf-8'),
 ('我建议仍用派发的数，理由在第二节。','我建议仍用派发的数，**不宜更紧**：真读时超过容差，那一颗的读取就丢了，见第二节。'),
 ('可替换的 3,247 窗也都相同 [C03]。','可替换的 3,247 窗也都相同 [C95]。') if False else ('5,858 窗都相同，可替换的 3,247 窗也都相同 [C03]。','5,858 窗都相同 [C03]，可替换的 3,247 窗也都相同 [C95]。'),
 ('真标签下若差得超过容差，程序会停下，不会悄悄放过。','\n- **真标签下若差得超过容差，那一颗的读取多半就丢了。** 比的时候标签已经打开，F 还没有封存 [C98]；只能回 `stage` 或 `end` [C19]，`stage` 用同一份标签、同一个容差重算，多半还是同一个差。所以这两格不宜定得比派发的更紧。'),
 ('- 预跑里两套拟合按容差的十分之一（1e-8 毫米）试，通过。','- 预跑里两套拟合按容差的十分之一试，通过：以毫米计的几项是 1e-8 毫米，N6 门槛是 1e-8 米。'),
 ('免标签那一遍 41 分钟，每颗约 26 分钟 [C77]。','免标签那一遍 41 分钟 [C94]，每颗约 26 分钟 [C77]。'),
 ('也是 24 窗 [C37]。','也是 24 窗 [C93]。'),
 ('用过了闸的说明原件重走。','用当时过了闸的说明原件重走。走完以后，复核又给说明补了四句（期限、连看、免标签那一遍丢了窗口怎么办），出了第二版；命令块逐字没有变 [C96]。'),
 ('用原始回执重算，填进去的数没有算错的。','用原始回执重算：内存换算错了，原来写成 5.5 和 16.3 GB，应为 5.8 和 17.1 GB；原来写的“182 GB 账本”，有约 12 GB 其实是输入。都已改，其余的数都对。'),
 ('\n\n删除脚本和搬到 D 盘的证据另有复核','\n\n**改完以后，又请两个没参与的会话对了一遍：** 该改的都改到了；另外指出 9 处，我核过都成立，都已改 [N02]。最要紧的一处：我原来只写“超过容差，程序会停下”，没有写那一颗会丢。\n\n删除脚本和搬到 D 盘的证据另有复核'))
t=(R/'make_delivery42.py').read_text('utf-8')
t=t.replace("R / 'WATCH_MTR_WOMD_FIRST_READ_20261224.md'","R / 'WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md'").replace("('WATCH_MTR_WOMD_FIRST_READ_20261224.md', '看守说明')","('WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md', '看守说明第二版')")
assert t.count('20261224_r2.md')>=2
put(R/'make_delivery42.py',t,("C92=('line',","C93=('line', SITE / 'b04.txt', 'off the 0.1 s grid 24'), C94=('line', R.parent / 'first_read_parent/records/trial_numbers41.txt', 'prelabel_20261006_01 seconds 2439'), C95=('line', SITE / 'b05_b06.txt', 'replaceable: windows 3247 | same 3247 different 0'),\n"
  "        C96=('line', R / 'records/watch42/watch_r1_r2.txt', 'the commands are the same, character by character: True'), C98=('line', R / 'code/staged_r11.py', \"keep(out,private,'F_product'\"), C92=('line',"),
  ("'total 7061 s = 1 h 58 min'","'20261006_01 seconds 1550'"))
put(R/'make_page42.py',(R/'make_page42.py').read_text('utf-8'),
 ("print(OUT, H(OUT))","print(OUT, H(OUT), '| {{NOW}} is still open: NOT the final digest, take that from the receipt of the gate')"),
 ("0 个；5,858 窗都相同，可替换的 3,247 窗也都相同 [C07]。","0 个；5,858 窗都相同 [C07]，可替换的 3,247 窗也都相同 [C09]。"),
 ("离它还有一万倍以上。'","离它还有一万倍以上。不宜定得更紧：真读时超过容差，标签已开而 F 还没封存，那一颗的读取多半就丢了。'"),
 ("k = [i for i, z in","k9 = [i for i, z in enumerate(count.read_text('utf-8').splitlines(), 1) if z.startswith('replaceable: windows 3247 | same 3247 different 0')][0]\nk = [i for i, z in"),
 ("      'N01 | nocode | 分级说明'","      'C09 | line | %s | %d | contains \"same 3247 different 0\"' % (at(count), k9), 'N01 | nocode | 分级说明'"))
