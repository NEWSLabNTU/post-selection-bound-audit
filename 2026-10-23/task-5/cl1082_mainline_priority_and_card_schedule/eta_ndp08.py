# NDPNet 08 main ledger on 243: rate and ETA from the times in REPORT_CL1073 (f0092870...) lines 17.
# Estimate only: log birth times are startup proxies (the report says so).
from datetime import datetime, timedelta

F = "%Y-%m-%d %H:%M:%S"
TOTAL_W, TOTAL_A = 5858, 3299254

s07 = datetime.strptime("2026-12-10 23:13:25", F)
e07 = datetime.strptime("2026-12-13 06:51:54", F)
h07 = (e07 - s07).total_seconds() / 3600
print("07: hours %.2f, windows/h %.1f, actions/h %.0f" % (h07, TOTAL_W / h07, TOTAL_A / h07))

s08 = datetime.strptime("2026-12-11 20:43:08", F)
t08 = datetime.strptime("2026-12-13 11:59:51", F)
w08, a08 = 3947, 2254715
h08 = (t08 - s08).total_seconds() / 3600
rw, ra = w08 / h08, a08 / h08
print("08: hours so far %.2f, windows/h %.1f, actions/h %.0f" % (h08, rw, ra))
print("08 vs 07 rate ratio: windows %.3f, actions %.3f" % (rw / (TOTAL_W / h07), ra / (TOTAL_A / h07)))

# main chat's two readings (relayed, not verified): 3,779 at about 10:35, 3,947 at 11:59:51
r_recent = (3947 - 3779) / (85.0 / 60)
print("recent (relayed) windows/h %.1f" % r_recent)

for name, rate, left in (("by windows, 08 average", rw, TOTAL_W - w08),
                         ("by actions, 08 average", ra, TOTAL_A - a08),
                         ("by windows, 07 rate", TOTAL_W / h07, TOTAL_W - w08),
                         ("by windows, recent relayed", r_recent, TOTAL_W - w08)):
    hrs = left / rate
    print("ETA %-28s %.1f h -> %s" % (name, hrs, (t08 + timedelta(hours=hrs)).strftime(F)))
