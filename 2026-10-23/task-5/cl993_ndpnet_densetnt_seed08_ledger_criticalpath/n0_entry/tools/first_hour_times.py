from datetime import datetime, timedelta
fwd = 58756 + 58756 + 53723
rate = 58.96
print("first-hour forwards", fwd, "minutes at 58.96/s", round(fwd / rate / 60, 1))
t = datetime.fromisoformat("2026-12-07T22:22:42+08:00")
left = 3060224
for r in (rate, rate / 2):
    print("rate", r, "end", (t + timedelta(seconds=left / r)).isoformat(timespec="minutes"))
print("r1 rss KiB 7765124 =", round(7765124 * 1024 / 1e9, 2), "GB", round(7765124 / 1024**2, 2), "GiB")
for k in (620384, 651540):
    print("r2 rss KiB", k, "=", round(k * 1024 / 1e9, 2), "GB")
