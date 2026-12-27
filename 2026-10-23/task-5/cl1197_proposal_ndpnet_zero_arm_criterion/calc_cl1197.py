"""CL1197: what a fully strict rerun of the N2 arms would cost on 118, from measured numbers. Estimate."""
MAIN, N2 = 3299254, 3150786; H = 26.4; LO, HI = 2.61, 3.45  # rows of one main ledger, rows of one N2 arm, card hours of one main ledger at one process on 118, strict/default ratios of CL1073
rows = MAIN + 3 * N2; h = H * rows / MAIN
print('ROWS a seed: main, zero N2, two positive N2', rows, '| default card hours a seed', round(h, 1), '| strict', round(h * LO), 'to', round(h * HI))
print('THREE SEEDS strict card hours', round(3 * h * LO), 'to', round(3 * h * HI), '| on two cards, days', round(3 * h * LO / 48, 1), 'to', round(3 * h * HI / 48, 1))
w = 10 * N2 / 5858; print('TEN WINDOWS rows of one program', round(w), '| two programs at 899 rows in 244.9 to 269.3 s, hours a seed', round(2 * w / 899 * 244.9 / 3600, 1), 'to', round(2 * w / 899 * 269.3 / 3600, 1))
