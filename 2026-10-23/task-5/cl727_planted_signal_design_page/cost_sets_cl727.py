# CL727: set counts and machine time of the planted-signal control as agreed (rulings 15:46, 16:56), by stage.
# Per-set seconds and slowdown are read from the CL709 cost output, not typed.
import re, sys
src = sys.argv[1]
t = open(src, encoding='utf-8').read()
m = re.search(r'G_DIRECT_SET_SECONDS=(\d+) P_DEL_SET_SECONDS=(\d+) SYN_RUN_SECONDS=(\d+) REAL_RUN_SECONDS=(\d+) SLOWDOWN=([\d.]+)', t)
g, p, syn, real, slow = int(m[1]), int(m[2]), int(m[3]), int(m[4]), float(m[5])
slow_exact = real / syn
print('READ g_set_s=%d p_set_s=%d slowdown_file=%s slowdown_exact=%.4f' % (g, p, m[5], slow_exact))
stages = {
 # name: (G_direct sets, P_del sets)
 'S1_identity': (1, 1),
 'S1_draw1_main_0_2_4_8_16_and_pdel_0_2_4_8': (5, 4),
 'S1_draw1_gated_4_8_16': (3, 0),
 'S1_draw1_negative_8': (1, 0),
 'S2_draw2_level4': (1, 0),
 'S2_zero_draws_2_to_19': (18, 18),
 'S3_repeat_rule_max': (4, 4),
}
G = sum(v[0] for v in stages.values()); P = sum(v[1] for v in stages.values())
for k, (a, b) in stages.items():
    s = a * g + b * p
    print('STAGE %s g=%d p=%d hours_syn=%.1f hours_slow=%.1f' % (k, a, b, s / 3600, s * slow_exact / 3600))
tot = G * g + P * p
print('TOTAL g_sets=%d p_sets=%d hours_syn=%.1f hours_slow=%.1f' % (G, P, tot / 3600, tot * slow_exact / 3600))
# reduced variant: 9 zero draws instead of 19 (stage 2 zero draws 2..9)
Gr, Pr = G - 10, P - 10
totr = Gr * g + Pr * p
print('TOTAL_9DRAWS g_sets=%d p_sets=%d hours_syn=%.1f hours_slow=%.1f' % (Gr, Pr, totr / 3600, totr * slow_exact / 3600))
# conditional persistence family: up to 5 draws, both policies
c = 5 * (g + p)
print('CONDITIONAL_PERSISTENCE_5 hours_syn=%.1f hours_slow=%.1f' % (c / 3600, c * slow_exact / 3600))
# CL725 total without the P_del repeat sets, for comparison
c725 = (G * g + (P - 4) * p)
print('CL725_COMPARABLE hours_syn=%.1f hours_slow=%.1f' % (c725 / 3600, c725 * slow_exact / 3600))
# levels in mm
d = 3.1852250056378315
for k in (2, 4, 8, 16):
    print('LEVEL %dxDelta=%.4fmm' % (k, k * d))
