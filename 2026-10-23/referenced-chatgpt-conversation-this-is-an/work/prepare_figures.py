from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(r"D:\Codex\2026-10-23\referenced-chatgpt-conversation-this-is-an")
OUT = ROOT / "work" / "journal_assets"
OUT.mkdir(parents=True, exist_ok=True)

sources = [
    Path(r"C:\Users\12254\AppData\Local\Temp\codex-file-preview-p007zQ\8f3f0b438509f8d58356fce694f6af21.jpg"),
    Path(r"C:\Users\12254\AppData\Local\Temp\codex-file-preview-KVTBuT\d4d025ba48197957c6951cf6015ff343.jpg"),
]

for idx, source in enumerate(sources, start=1):
    image = Image.open(source).convert("L")
    crop_top = 45 if idx == 1 else 42
    image = image.crop((0, crop_top, image.width, image.height))
    image = ImageEnhance.Contrast(image).enhance(1.18)
    image = ImageOps.autocontrast(image, cutoff=0.5)
    image.save(OUT / f"field_test_{idx}_gray.png", optimize=True)

# Vehicle photograph from the remote-controlled field test. The crop removes most
# of the empty floor while retaining enough of the test environment for context.
vehicle_source = Path(r"C:\Users\12254\xwechat_files\wxid_p856ec0ugt7y22_1547\temp\RWTemp\2026-10\9e20f478899dc29eb19741386f9343c8\306b5e1e594d84fb8d065781c4f070d0.jpg")
vehicle = Image.open(vehicle_source).convert("L")
vehicle = vehicle.crop((620, 420, 3040, 2140))
vehicle = ImageEnhance.Contrast(vehicle).enhance(1.12)
vehicle = ImageOps.autocontrast(vehicle, cutoff=0.6)
vehicle.save(OUT / "field_vehicle_setup_gray.png", optimize=True)

vehicle_color = Image.open(vehicle_source).convert("RGB")
vehicle_color = vehicle_color.crop((620, 420, 3040, 2140))
vehicle_color.save(OUT / "field_vehicle_setup_color.jpg", quality=95, optimize=True)

speed = [0.564, 0.562, 0.563, 0.609, 0.586, 0.482, 0.504, 0.726,
         0.614, 0.426, 0.614, 0.630, 0.624, 0.467, 0.047]
angle_error = [-6.66, 4.44, -6.87, -9.11, 4.81, 15.47, -8.61, -8.87,
               8.21, -1.26, -15.08, -0.76, 8.54, -1.84, -2.06]
sample = list(range(1, len(speed) + 1))

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.edgecolor": "black",
    "axes.linewidth": 0.8,
    "figure.dpi": 160,
})
fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.45), constrained_layout=True)
axes[0].plot(sample, speed, color="black", marker="o", markersize=2.8, linewidth=1.0)
axes[0].set_xlabel("Logged sample")
axes[0].set_ylabel("Speed (m/s)")
axes[0].set_title("Cartographer speed")
axes[0].grid(True, color="0.85", linewidth=0.5)
axes[0].set_xlim(1, 15)

axes[1].axhline(0, color="0.35", linewidth=0.7)
axes[1].plot(sample, angle_error, color="black", marker="s", markersize=2.8,
             linewidth=1.0, linestyle="--")
axes[1].set_xlabel("Logged sample")
axes[1].set_ylabel("Direction - heading (deg)")
axes[1].set_title("Directional consistency")
axes[1].grid(True, color="0.85", linewidth=0.5)
axes[1].set_xlim(1, 15)
fig.savefig(OUT / "representative_field_metrics.pdf", bbox_inches="tight")
fig.savefig(OUT / "representative_field_metrics.png", bbox_inches="tight")
plt.close(fig)
