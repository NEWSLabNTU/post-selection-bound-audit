"""Write DELIVERY_..._20261212_r2.md from the gated, never sent r1 text: job tables without the two ledgers, the released arrangement, the r2 chain.
usage: python -B make_delivery_r2.py"""
from pathlib import Path

H = Path(__file__).resolve().parent
NAME = 'DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212%s.md'
old = (H / (NAME % '')).read_text(encoding='utf-8').split('\n')
rows = [x for x in old if x.startswith('| N') and '`' in x]
assert len(rows) == 12, len(rows)
top1 = [x for x in old if x.startswith('| K')]
assert len(top1) == 4
claims = {x.split(' | ')[0]: x for x in old if x[:1] == 'C' and x[1:3].isdigit() and ' | ' in x}
R = r'T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records' + '\\'
P = r'T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212' + '\\'
body = '''# CL1017-27、-31 交付 r2：06 生产已启动，噪声放行包，Top-1 读数，118 两卡自动接续已挂起 [C01][C02]

Tier 1 - 判错的代价是 06 的噪声白跑、或卡空着；恢复途径：都不读标签，改了重跑即可，118 上放一个 STOP 文件就能停下接续。
Action: none

写于 {{NOW}}，CL829 MTR nuPlan 执行会话。收件：科研（7）。接着 06 生产放行件 [C03]。
本件取代 DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212.md，那一份没有发出过：它写好时您的放行件已经到了，安排不同 [N01]。

## 1 06 生产：已照放行件启动

- 12-12 16:19:23 在 118 GPU1 上启动，用的是放行件写的工具和包装程序 [C04]。启动前卡上没有进程 [C05]。
- 启动后约 4 分半钟，已做 85,541 个动作，共 2,563,170 个 [C06]。照这个速度，正式账本约 18:40 跑完；证书账本随后接着跑，约 12-13 05:30 跑完 [N01]。
- 两份账本跑完、或链停下时，我再报退出码和日志末尾 [N01]。

## 2 请您做的：放行 06 的噪声

**在放行件里写上要放行的作业文件摘要。** 放行件到了，我把它放上 118，写到的作业就按次序自动开始，没写的不会动 [C07]。**最好在 12-13 01:30 前给我，** 那时 GPU0 会空出来，晚了它就空着等 [N01]。

| 06 的噪声 | 卡 | 作业文件摘要 |
|---|---|---|
''' + '\n'.join(rows) + '''

每份账本只会跑一次，两张卡的作业文件是二选一，所以 12 份都请写上 [C08]。

**有三处是我定的，您不同意就说：**
1. **K4 不过时，噪声改在 GPU1 上跑，不上 GPU0。** 您在补充 31 里写的是 GPU0 直接跳到噪声 [C02]。但噪声的零幅核对要求与正式账本逐位相同 [C09]，正式账本是 GPU1 跑的。K4 不过就说明两张卡逐位不同，在 GPU0 上跑，这项核对多半过不了 [N01]。
2. **噪声共六份账本：** 两份零幅核对、三份 0.1 m，再加 N2 的 0.01 m。登记的重测读法第一步要比较 0.01 m 和 0.1 m [C10]，您给 NDPNet 定的也是两档都做 [C11]。
3. **GPU1 跑完证书账本后也接噪声，** 不只 GPU0 [C08]。

## 3 Top-1 读数（补充 27 第 1 节第 2 项）

用已存的账本在 CPU 上算，Top-1 轨迹前 30 帧 [C12]：

| 组 | 动作数 | 超 0.1 mm | 超 1 mm | 最大 |
|---|---|---|---|---|
''' + '\n'.join(top1).replace('[C11]', '[C13]').replace('[C12]', '[C46]').replace('[C13] | 18,832 | 3', '[C47] | 18,832 | 3').replace('[C14]', '[C48]') + '''

**登记读数用的那条轨迹，没有一个动作超过 1 mm。** 超过 0.1 mm 的共 5 个动作，都在两组装批比较里 [C13][C46][C47][C48]。K7 的双精度判别也跑完了，四组都是五条全过 [C15]。

## 4 118 上现在挂着什么

三条线在 tmux 里，16:26 挂起，不靠我的电脑 [C16]。它们不碰上面两份账本，只等这两份的退出码 [C17]。
- **GPU0：** 在等 DenseTNT 08 的训完回执 [C18]。只看“卡空了”不够，训练重启时也会空一下 [N01]。回执到后跑 K4，用原程序原作业；K4 通过就接噪声 [C08]。按它每轮约 1.7 小时推算，约 12-13 01:30 交出来 [N01]。
- **GPU1：** 证书账本跑完后接噪声 [C08]。
- **CPU：** 每份账本跑完做整份读回，再做两项零幅核对 [N01]。

**先后关系：** 正式账本没跑完、或整份读回不过，都没有噪声 [C19]。0.1 m 和 0.01 m 的要等零幅核对通过 [C20]。零幅核对不过就停下报您 [N01]。

**我换过一次：** 16:16 先挂了第一版，它按补充 31 把证书排到 GPU0。读到您的放行件后，16:19 用 STOP 文件停掉，没起过任何作业，再换成现在这版 [C21]。

## 5 用时与空间（按实测速度外推）

噪声六份共约 1,514 万行，一张卡约 11 小时，约 265 GB [N01]。两张卡照上面接，约 12-13 上午 9 到 10 点跑完 [N01]。lab drive 还有 17,512 GB [C22]。

## 6 演练与验收

- 接续程序在 118 上用替身演练，25/25 [C23]。您点名的三种都在内：正式账本不过不起噪声、没有放行件不起、卡没空只等 [C24]。
- 读回与零幅核对用已有的 32 窗账本测，18/18 [C25]。放行件放置工具 8/8 [C26]。
- 验收计划 [C27]，接续程序 [C28]，队列 [C29]，整包的文件清单 [C30]。运行前都已记下摘要 [N01]。

## 7 还没有的

- 噪声和 K4 都还没跑，全量噪声也没有演练过 [N01]。
- **07、08 不在这个队列里。** 它们的作业要写进检查点摘要，得等训练结束；进生产前各自还要先过 K5 到 K8 [C49]。我会在它们训完前写好并演练 [N01]。
- 大幅度噪声（0.3、1、3 m）没有排 [N01]。

```claims
'''


def ren(new, was):
    return claims[was].replace(was, new, 1)


out = 'output | ' + R
L = [claims['C01'], claims['C02'],
     r'C03 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1017_21_S06_PRODUCTION.md | 5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b',
     'C04 | ' + out + r'prod_start_s06_gpu1.txt | regex ^2026-12-12T16:19:23\+08:00 start prod_formal_s06 waits 0 failures 0$ | exactly 1',
     'C05 | ' + out + r'prod_start_s06_gpu1.txt | regex ^CARD_APPS \[\]$ | exactly 1',
     'C06 | ' + out + r'prod_read_s06_01.txt | regex ^\{"event": "progress", .+"of": 2915, "actions": 85541, "since_go_s": 273\}$ | exactly 1',
     'C07 | ' + out + r'prod_chain_rehearse_02.txt | regex ^PASS (without a release only K4 and the read-backs run, .+\|a release of the two zero ledgers starts these two and nothing else .+)$ | exactly 2',
     'C08 | ' + out + r'prod_chain_rehearse_02.txt | regex ^PASS (after the receipt: K4, then noise on GPU0 .+\|after the certificate ledger GPU1 takes noise too; all six end PASS, each once .+\|02 k4 fails: GPU0 runs no ledger, .+)$ | exactly 3',
     ren('C09', 'C07'), ren('C10', 'C08'), ren('C11', 'C09'), ren('C12', 'C10'), ren('C13', 'C11'), ren('C46', 'C12'), ren('C47', 'C13'), ren('C48', 'C14'), claims['C15'],
     'C16 | ' + out + r'prod_chain_r2_arm.txt | regex ^mtr06_(cpu\|gpu0\|gpu1): 1 windows \(created Sat Dec 12 16:26:18 2026\)$ | exactly 3',
     'C17 | ' + out + r'prod_chain_rehearse_02.txt | regex ^PASS before the formal ledger has ended nothing runs; then only its read-back $ | exactly 1',
     'C18 | ' + out + r'prod_chain_r2_arm.txt | regex ^.+completion receipt: FileNotFoundError.+"task": "k4_two_cards".+$ | exactly 1',
     'C19 | ' + out + r'prod_chain_rehearse_02.txt | regex ^PASS (04 formal failed: no noise at all .+\|a failed read-back of the formal ledger stops all noise )$ | exactly 2',
     'C20 | ' + out + r'prod_chain_rehearse_02.txt | regex ^PASS (zero gates before the ledgers that need them \|gate V fails: .+\|gate R fails: .+)$ | exactly 3',
     'C21 | ' + out + r'prod_chain_stop_01.txt | regex ^NO_LANE_LEFT$ | exactly 1',
     'C22 | ' + out + r'prod_chain_rehearse_02.txt | regex ^17512G$ | exactly 1',
     'C23 | ' + out + r'prod_chain_rehearse_02.txt | regex ^CHAIN_REHEARSAL PASS 25/25$ | exactly 1',
     'C24 | ' + out + r'prod_chain_rehearse_02.txt | regex ^PASS (04 formal failed: .+\|without a release only K4 .+\|another process on a card: wait; .+)$ | exactly 3',
     'C25 | ' + out + r'prod_chain_rehearse_02.txt | regex ^CPU_TOOLS PASS 18/18$ | exactly 1',
     'C26 | output | ' + P + r'chain_r2\records\test_place_release_02.txt | regex ^PLACE_RELEASE PASS 8/8$ | exactly 1',
     'C27 | sha | ' + P + r'chain_r2\ACCEPTANCE_PLAN_CHAIN_118_r2.md | 1f1fa07ba6cf82a4b2d57c79194de1ba34fcc0a1804658c7fedb6e36e435d005',
     'C28 | sha | ' + P + r'chain_r2\tools\chain118.py | d14b9634f3311fa98443c8726a9b0c3b91b765be41c0473eb6bd02f8bb324366',
     'C29 | sha | ' + P + r'chain_r2\QUEUE_S06.json | 9ba3e3a4f0cf1809156181268af8a4956982ac10383c17a822ad9225abe2be95',
     'C30 | ' + out + r'prod_chain_r2_deploy.txt | regex ^4a33012a5b713a8f96dd16a4954f9b0f0c41c53df9bd8f975d4239bd4569e390  SHA256SUMS$ | exactly 1',
     ren('C49', 'C30')]
L += [claims['C%d' % i].replace('chain_r1', 'chain_r2') for i in range(34, 46)]
L.append("N01 | nocode | executor's own statement of design choices, estimates from the measured speeds, and what is not done")
(H / (NAME % '_r2')).write_bytes((body + '\n'.join(L) + '\n```\n').encode('utf-8'))
print('WRITTEN')
