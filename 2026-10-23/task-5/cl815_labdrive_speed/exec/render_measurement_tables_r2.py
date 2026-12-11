import json
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath


report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
packets = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
packet_rates = {(e["round"], e["mode"], e["workers"]): e["rx_packets_s"] for e in packets}


def seconds(nanos):
    return f"{nanos / 1e9:.3f}"


def stamp(iso):
    return datetime.fromisoformat(iso).strftime("%H:%M:%S.%f")[:-3]


def row(*values):
    print("| " + " | ".join(str(value) for value in values) + " |")


print("### Writes and retained files\n")
row("File", "Retained bytes", "Write s", "Write MB/s")
row("---", "---:", "---:", "---:")
for file in report["write_files"]:
    row(f"`{PurePosixPath(file['path']).name}`", f"{file['bytes']:,}", seconds(file["elapsed_ns"]), file["mb_s"])
total = report["write_total"]
row("Total", f"{total['bytes']:,}", seconds(total["elapsed_ns"]), total["mb_s"])
print(f"\nThe write sequence occupied {seconds(total['wall_ns'])} s of wall time, including the intervening direct-I/O capability check.\n")

print("### Read measurements\n")
row("Round", "Pattern", "Readers", "Start → recorded end (Taipei)", "Useful bytes", "Read s", "MB/s", "Completed requests", "Median ms", "P95 ms")
row("---:", "---", "---:", "---", "---:", "---:", "---:", "---:", "---:", "---:")
for phase in report["phases"]:
    median = "—" if phase["latency_median_ms"] is None else f"{phase['latency_median_ms']:.3f}"
    p95 = "—" if phase["latency_p95_ms"] is None else f"{phase['latency_p95_ms']:.3f}"
    row(phase["round"], phase["mode"], phase["workers"], f"{stamp(phase['time_start'])} → {stamp(phase['time_end'])}",
        f"{phase['bytes']:,}", seconds(phase["elapsed_ns"]), phase["mb_s"], f"{phase['requests']:,}", median, p95)
print(f"\nThe second round started {seconds(report['round_gap_ns'])} s after the first round finished.\n")

print("### Read telemetry\n")
row("Round", "Pattern", "Readers", "eno1 RX MB/s", "eno1 RX packets/s", "SSHFS CPU, % of one core", "SSHFS user / system s", "Ping replies", "RTT min / mean / max / mdev ms")
row("---:", "---", "---:", "---:", "---:", "---:", "---:", "---:", "---:")
for phase in report["phases"]:
    ping = phase["ping"]
    rtt = " / ".join(f"{value:.3f}" for value in ping["rtt_ms"]) if ping["rtt_ms"] else "—"
    processes = [entry for entry in phase["cpu"].values() if entry["name"] == "sshfs"]
    (process,) = processes
    signature = (phase["round"], phase["mode"], phase["workers"])
    row(*signature, phase["rx_mb_s"], f"{packet_rates[signature]:,.1f}", f"{process['one_core_pct']:.2f}%",
        f"{process['user_seconds']:.2f} / {process['system_seconds']:.2f}", f"{ping['received']}/{ping['sent']}", rtt)

print("\n### Same-offset cache control\n")
row("Operation", "Useful bytes", "Read s", "Payload MB/s", "eno1 received bytes", "RX / payload")
row("---", "---:", "---:", "---:", "---:", "---:")
for control in report["control"]:
    if control["label"] == "capability":
        continue
    received = control["rx_after"] - control["rx_before"]
    row(control["label"].replace("_", " "), f"{control['bytes']:,}", seconds(control["elapsed_ns"]),
        control["mb_s"], f"{received:,}", f"{received / control['bytes']:.6f}")
