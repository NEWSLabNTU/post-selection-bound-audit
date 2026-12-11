"""Numbers for CAUSE_LEDGER_VS_ENTRY_RATE_20261211.md, read from saved outputs and records only.

Inputs: outputs/CAUSE_WINDOW_MIX_20261211.txt (segment ratios), n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json,
n0_entry/records/status_first_hour_01_d.txt (12-11 15:11 df of /mnt/p5plus, the '== disk' section),
n0_entry/records/ckpt_list133_01.txt (ledger folder sizes), the PC clock.
Usage: python -B cause_numbers_20261211.py OUT_TXT
"""
import datetime as dt, json, re, sys
from pathlib import Path

CP = Path(__file__).resolve().parents[1]
out = []


def say(s):
    out.append(s); print(s, flush=True)


now = dt.datetime.now().astimezone()
say(f'clock {now.isoformat(timespec="seconds")}')
mix = (CP / 'outputs/CAUSE_WINDOW_MIX_20261211.txt').read_text(encoding='utf-8')
seg = []
ledger = None
for line in mix.splitlines():
    m = re.match(r'D\. ledger (\d+):', line)
    if m:
        ledger = m.group(1)
    m = re.match(r'\s+windows (\d+)\.\.(\d+): ([\d,]+) forwards, measured ([\d,]+) s \(([\d.]+) ms/forward\).*ratio measured/stratum ([\d.]+)', line)
    if m:
        seg.append(dict(ledger=ledger, lo=int(m.group(1)), hi=int(m.group(2)), F=int(m.group(3).replace(',', '')),
                        ms=float(m.group(5)), ratio=float(m.group(6))))
whole = {m.group(1): float(m.group(2)) for m in re.finditer(r'D\. ledger (\d+):.*?whole run: .*?ratios ([\d.]+),', mix, re.S)}
big = [s for s in seg if s['F'] >= 100000]
lo = min(big, key=lambda s: s['ratio']); hi = max(big, key=lambda s: s['ratio'])
say(f'segments with >= 100,000 forwards: {len(big)} of {len(seg)}; ratio measured/stratum min {lo["ratio"]:.2f} '
    f'(ledger {lo["ledger"]} windows {lo["lo"]}..{lo["hi"]}), max {hi["ratio"]:.2f} (ledger {hi["ledger"]} windows {hi["lo"]}..{hi["hi"]})')
say(f'whole-run ratios measured/stratum: 06 {whole["20261006"]:.3f}, 07 {whole["20261007"]:.3f}')
h = json.loads((CP / 'n0_entry/outputs/HOURS_FIRST_HOUR_20261211.json').read_text())
a1 = h['option_A_per_seed_with_landed']['with_O']
a3 = h['three_seeds_with_landed']['A_with_O']
for name, r in (('entry (card not shared)', 1.0), (f'lowest segment {lo["ratio"]:.2f}', lo['ratio']),
                (f'06 whole run {whole["20261006"]:.3f}', whole['20261006']), (f'07 whole run {whole["20261007"]:.3f}', whole['20261007']),
                (f'highest segment {hi["ratio"]:.2f}', hi['ratio'])):
    say(f'option A with O at {name}: per seed {a1 * r:.1f} h ({a1 * r / 24:.2f} d); three seeds {a3 * r:.1f} h ({a3 * r / 24:.2f} d)')
end = dt.datetime(2026, 12, 29, 0, 0, tzinfo=now.tzinfo)
say(f'hours from the clock to 2026-12-29 00:00: {(end - now).total_seconds() / 3600:.1f} h')
st = (CP / 'n0_entry/records/status_first_hour_01_d.txt').read_text(encoding='utf-8', errors='replace').splitlines()
k = st.index('== disk')
m = re.match(r'/dev/nvme1n1p1\s+\d+\s+\d+\s+(\d+)\s+\d+%\s+/mnt/p5plus', st[k + 2])
avail = int(m.group(1))
say(f'133 /mnt/p5plus available at 12-11 15:11 (status record line {k + 3}): {avail:,} B = {avail / 1e9:.2f} GB')
ck = (CP / 'n0_entry/records/ckpt_list133_01.txt').read_text(encoding='utf-8', errors='replace')
led = {m.group(1): int(m.group(2)) for m in re.finditer(r'ledger_densetnt_(\d+): 1 sqlite; (\d+) B', ck)}
both = sum(led.values())
noise = h['storage_per_seed_with_landed']['option_A_with_O_GB'] * 1e9
need1 = led['20261007'] + noise
say(f'ledgers 06 + 07 on /mnt/p5plus: {both:,} B = {both / 1e9:.2f} GB')
say(f'available after moving both ledgers off /mnt/p5plus: {(avail + both) / 1e9:.2f} GB')
say(f'DenseTNT 08 ledger (07 size) + one noise seed A with O: {need1 / 1e9:.2f} GB; margin after the move {(avail + both - need1) / 1e9:.2f} GB')
need2 = led['20261007'] + 2 * noise
say(f'08 ledger + two noise seeds A with O: {need2 / 1e9:.2f} GB; shortfall after the move {(need2 - avail - both) / 1e9:.2f} GB')
say(f'one noise seed A with O alone after the move and after the 08 ledger also leaves: margin {(avail + both - noise) / 1e9:.2f} GB')
Path(sys.argv[1]).write_text('\n'.join(out) + '\n', encoding='utf-8')
