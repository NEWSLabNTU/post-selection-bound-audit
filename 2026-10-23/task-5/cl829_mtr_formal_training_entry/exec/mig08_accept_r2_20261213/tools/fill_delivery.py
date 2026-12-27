"""Fill the speed section and the path prefix of DELIVERY_MTR08_MIG_ACCEPT_R2_20261213.md (draft, before its first gate run)."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'DELIVERY_MTR08_MIG_ACCEPT_R2_20261213.md'
s = p.read_text(encoding='utf-8')
speed = '''| 第 20 到 232 批 | 每批秒数 |
|---|---|
| 08（现在） | 1.43 [C21] |
| 06（同一段） | 0.89 [C21] |

照这个速度直推，40 轮要 175.6 小时 [C21]，约 12-20 23:30 训完 [N01]。按 06 的速度是 12-18 晚 [N01]。这只是开头几分钟，第一轮跑完才算数 [N01]。

- **不像是显卡的问题：** 开训后 GPU0 没有降频 [C22]。同样的短训，MIG 每批 0.813 秒 [C23]，整卡 0.758 秒 [C24]，只差约 7% [N01]。
- **更像是数据盘在争抢：** `/tmp3` 在 sdc 上 [C25]。20 秒里它忙了 19.1 秒 [C26][C27]。读它的是 MTR nuPlan 08 和 Wayformer WOMD 08 两个训练 [C28][C29]。这是推断，没有单独试验过 [N01]。
- **可能的连带影响：** Wayformer WOMD 08 也可能被拖慢，我没有量它 [N01]。

我 17:37 和 20:33 再各量一次 [N01]。现在不需要你们决定什么 [N01]。'''
claims = r'''C21 | output | @F@\records\read_disk08_1604.txt | regex ^08 from batch 20 to 232: 1\.4331 s/batch; 06 same 0\.8908; linear 40 epochs 175\.6 h$ | exactly 1
C22 | output | @F@\records\read_slow08_1601.txt | regex ^ +HW Slowdown +: Not Active$ | exactly 1
C23 | output | @F@\records\read_slow08_1601.txt | regex ^MIG acceptance native_a today +batch_s +n 14 median 0\.813 .+$ | exactly 1
C24 | output | @F@\records\read_slow08_1601.txt | regex ^whole-card short native_a 12-02 +batch_s +n 14 median 0\.758 .+$ | exactly 1
C25 | output | @F@\records\read_disk08_1604.txt | regex ^/dev/sdc ext4$ | exactly 1
C26 | output | @F@\records\read_disk08_1604.txt | regex ^sdc sectors_read 18039049178 .+ busy_ms 722055108$ | exactly 1
C27 | output | @F@\records\read_disk08_1604.txt | regex ^sdc sectors_read 18039204602 .+ busy_ms 722074232$ | exactly 1
C28 | output | @F@\records\read_disk08_1604.txt | regex ^cl829-mtr-nuplan-s20261008/MTR_NUPLAN processes 10 read_bytes [0-9]+$ | exactly 2
C29 | output | @F@\records\read_disk08_1604.txt | regex ^womd-s20261008-v1-application-corrected processes 10 read_bytes [0-9]+$ | exactly 2'''
for a, b in (('@SPEED@', speed), ('@SPEEDCLAIMS@', claims)):
    assert s.count(a) == 1
    s = s.replace(a, b)
s = s.replace('@F@', r'T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213')
assert '@' not in s.split('```claims')[0]
p.write_bytes(s.encode('utf-8'))
