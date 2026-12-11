# CL730: set counts and machine time for design r4 (upper counts), per-set seconds read from the CL709 cost output.
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'G_DIRECT_SET_SECONDS=(\d+) P_DEL_SET_SECONDS=(\d+) SYN_RUN_SECONDS=(\d+) REAL_RUN_SECONDS=(\d+)', t)
g, p, syn, real = map(int, m.groups()); sl = real / syn
print('READ g_set_s=%d p_set_s=%d slowdown_exact=%.4f' % (g, p, sl))
st = [
 ('S1_identity', 1, 1),
 ('S1_draw1_main_and_pdel', 5, 4),
 ('S1_draw1_gated_4_8_16', 3, 0),
 ('S1_draw1_negative_8', 1, 0),
 ('S2_draw2_main_level4', 1, 0),
 ('S2_zero_draws_2_to_19', 18, 18),
 ('S3_repeat_main_max', 4, 4),
 ('S3_repeat_gated_max', 4, 0),
 ('S3_persistence_ladder_max_zero_L1_below', 3, 3),
]
G = P = 0
for n, a, b in st:
    G += a; P += b
    s = a * g + b * p
    print('STAGE %s g=%d p=%d hours_syn=%.1f hours_slow=%.1f' % (n, a, b, s / 3600, s * sl / 3600))
tot = G * g + P * p
print('TOTAL_UPPER_19 g_sets=%d p_sets=%d hours_syn=%.1f hours_slow=%.1f days_slow=%.2f' % (G, P, tot / 3600, tot * sl / 3600, tot * sl / 86400))
tot9 = (G - 10) * g + (P - 10) * p
print('TOTAL_UPPER_9 g_sets=%d p_sets=%d hours_syn=%.1f hours_slow=%.1f' % (G - 10, P - 10, tot9 / 3600, tot9 * sl / 3600))
for B in (19, 9):
    c = B * (g + p)
    print('CONDITIONAL_FAMILY2_B%d hours_syn=%.1f hours_slow=%.1f' % (B, c / 3600, c * sl / 3600))
