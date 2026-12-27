"""Seed-08 certificate: rates from two reads and the end if they hold. Extrapolation only. usage: none (numbers copied from records)"""
TOTAL = 3150786; BYTES_B, ACT_B = 3079398963, 176306                     # ssh133_48, 16:00:35
ra = 67567 / (1797062164.8607588 - 1797060053)                           # ssh139_48; part A start 15:20:53 on 139's clock
rb = (176306 - 64417) / (1797062435.1 - 1797058125)                      # ssh133_48 and ssh133_40 (14:48:45)
left = TOTAL - 67567 - ACT_B; s = left / (ra + rb); s2 = left / (28.78 + 14.56)
print("RATE A %.1f B %.1f actions/s; left %d; %.1f h at these rates, %.1f h at 28.78 + 14.56" % (ra, rb, left, s / 3600, s2 / 3600))
print("PART_B rest %.1f GB (%.0f bytes per action)" % (rb * s * BYTES_B / ACT_B / 1e9, BYTES_B / ACT_B))
