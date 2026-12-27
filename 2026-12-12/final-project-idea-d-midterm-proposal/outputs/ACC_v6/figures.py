"""Redraw the deterministic ACC results at the report’s physical page width."""
from argparse import ArgumentParser
from pathlib import Path
import json

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
from matplotlib.transforms import ScaledTranslation
import numpy as np
import pandas as pd
from scipy.io import loadmat


ROOT = Path(__file__).resolve().parent
MM = 1 / 25.4
REPORT_WIDTH_MM = 164
INK = "#22272b"
REF = "#656b70"
BLUE = "#205879"
WARM = "#ad512e"
GREEN = "#377566"
NAVY = "#244f69"
GRAPHITE = "#515960"
TUNING = {"N": (GRAPHITE, "--"), "C": (BLUE, "-")}
TUNE_LABEL = {"N": "N 標稱整定", "C": "C 覆蓋整定"}
FLEET = {
    "H": (GRAPHITE, ":", "s", "H 同質"),
    "O": (BLUE, "-", "o", "O 前快後慢"),
    "A": (WARM, "--", "^", "A 快慢穿插"),
}
LAGS = [
    (0.10, "#78828a", ":"),
    (0.35, GREEN, "-."),
    (0.475, BLUE, "--"),
    (0.60, WARM, "-"),
]
# Three neighbouring vehicles form one colour group. Dashes repeat within groups.
FOLLOWERS = [
    (color, pattern)
    for color in (BLUE, GRAPHITE, WARM)
    for pattern in ("-", (0, (4.2, 1.8)), (0, (1.1, 1.65)))
]
LEADER = (INK, (0, (6.1, 1.8, 1.2, 1.8)))
PAPER_FIGURES = {
    "06_headway", "07_diagnostics", "pulse_ON", "01_frequency",
    "03_speed", "local_gaps", "04_mismatch", "window_means",
}


def configure_type():
    cjk = ROOT / "report/fonts/ACCReportHan-Regular.ttf"
    font_manager.fontManager.addfont(str(cjk))
    cjk_name = font_manager.FontProperties(fname=cjk).get_name()
    installed = set(font_manager.get_font_names())
    families = [family for family in ("Arial", "Helvetica", "DejaVu Sans") if family in installed]
    families.append(cjk_name)
    mpl.rcParams.update({
        "font.family": families, "font.sans-serif": families,
        "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8.7,
        "axes.titleweight": "normal", "text.color": INK, "axes.labelcolor": INK,
        "axes.edgecolor": INK, "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": .68, "axes.grid": False, "axes.axisbelow": True,
        "xtick.labelsize": 7.2, "ytick.labelsize": 7.2, "xtick.color": INK,
        "ytick.color": INK, "xtick.major.size": 2.4, "ytick.major.size": 2.4,
        "xtick.major.width": .65, "ytick.major.width": .65, "xtick.major.pad": 2.4,
        "ytick.major.pad": 2.4, "axes.labelpad": 3, "legend.frameon": False,
        "legend.fontsize": 7.5, "axes.formatter.useoffset": False,
        "lines.linewidth": 1.12, "pdf.fonttype": 42, "ps.fonttype": 42,
        "svg.fonttype": "none", "savefig.dpi": 600, "figure.facecolor": "white",
        "savefig.facecolor": "white", "figure.dpi": 144, "path.simplify": False,
    })


def panel_grid(titles, height=60, rows=1):
    fig, matrix = plt.subplots(rows, 2, squeeze=False, figsize=(REPORT_WIDTH_MM * MM, height * MM))
    height_pt = height * MM * 72
    top_pad = 38 if rows == 1 else 42
    fig.subplots_adjust(left=.107, right=.984, top=1-top_pad/height_pt,
                        bottom=29/height_pt, wspace=.32, hspace=.61)
    axes = list(matrix.flat)
    for letter, ax, title in zip("abcdef", axes, titles):
        ax.set_title(title, loc="left", pad=4)
        anchor = ax.transAxes + ScaledTranslation(-29/72, 4.8/72, fig.dpi_scale_trans)
        ax.text(0, 1, letter, transform=anchor, fontweight="bold", fontsize=10,
                ha="left", va="baseline", clip_on=False)
        ax.tick_params(direction="out")
    return fig, axes


def key(label, color, style="-", marker=None, filled=False, width=1.25):
    return Line2D([], [], label=label, color=color, linestyle=style, lw=width,
                  marker=marker, markersize=3.4, markeredgewidth=.7,
                  markeredgecolor=color, markerfacecolor=color if filled else "white")


def legend_strip(fig, keys, columns=None):
    fig.legend(handles=keys, loc="upper center", bbox_to_anchor=(.5, .986),
               ncol=columns or len(keys), borderaxespad=0, borderpad=0,
               columnspacing=1.1, labelspacing=.6, handlelength=2.45, handletextpad=.48)


def tune_keys():
    return [key(TUNE_LABEL[k], *style) for k, style in TUNING.items()]


def fleet_keys():
    return [key(label, color, style, marker) for color, style, marker, label in FLEET.values()]


def two_tunings():
    return ["標稱整定 N", "覆蓋整定 C"]


def set_labels(ax, x, y):
    ax.set_xlabel(x)
    ax.set_ylabel(y)


def reference(ax, value, vertical=False):
    draw = ax.axvline if vertical else ax.axhline
    return draw(value, ls=(0, (3, 2.6)), lw=.78, color=REF, zorder=1)


def load_table(name):
    # Native MATLAB tables have priority. Two post-selection sweeps are in results/.
    path = ROOT / "matlab_results" / (name + ".csv")
    if not path.is_file():
        path = ROOT / "results" / (name + ".csv")
    return pd.read_csv(path)


def pulse_data(code):
    name = code + "_pulse.mat"
    native = ROOT / "matlab_results/data" / name
    if native.is_file():
        return loadmat(native, simplify_cells=True)["y"]
    return loadmat(ROOT / "data" / name, simplify_cells=True)


def frequency_data(code):
    native = ROOT / "matlab_results/data" / (code + "_freq.mat")
    if native.is_file():
        data = loadmat(native, simplify_cells=True)
        return data["w"], data["G"], data["H"]
    data = loadmat(ROOT / "data/frequency.mat", simplify_cells=True)
    return data["omega"], data[code]["G"], data[code]["H"]


def frequency_plot(fits):
    fig, axes = panel_grid(["最慢跟隨車（τ = 0.60 s）", "領航車至末車（O 與 A）"])
    for tune, (color, style) in TUNING.items():
        omega, adjacent, cumulative = frequency_data("O" + tune)
        hz = omega / (2*np.pi)
        run = fits.query("group == 'O' and tune == @tune and i == 9").sort_values("Hz")
        for ax, theory, field in zip(axes, (adjacent, cumulative), ("adj_gain", "from0_gain")):
            ax.plot(hz, np.abs(theory[:, -1]), color=color, ls=style)
            ax.plot(run.Hz, run[field], ls="none", marker="o" if tune == "N" else "s",
                    ms=3.35, mfc="white", mec=color, mew=.9, zorder=4)
    for ax, label, ymax in zip(axes, ("相鄰速度增益", "頭尾速度增益"), (1.67, 1.32)):
        reference(ax, 1)
        ax.set(xlim=(0, .525), ylim=(-.015, ymax), xticks=np.arange(0, .51, .1))
        set_labels(ax, "頻率 (Hz)", label)
        ax.yaxis.set_major_locator(MaxNLocator(5))
    legend_strip(fig, tune_keys() + [key("時域擬合", INK, "none", "o")])
    return fig


def position_plot(vehicles, gap=False):
    fig, axes = panel_grid(two_tunings(), height=56 if gap else 60)
    for ax, tune in zip(axes, TUNING):
        for group, (color, style, marker, _) in FLEET.items():
            run = vehicles.query("group == @group and tune == @tune and Hz == 0").sort_values("i")
            ax.plot(run.i, run.gap_min if gap else run.e_peak, color=color, ls=style,
                    marker=marker, ms=3.05, mfc="white", mec=color, mew=.78)
        ax.set(xlim=(.8, 9.2), xticks=range(1, 10))
        if gap:
            if tune == "N":
                ax.set(ylim=(20.386, 20.516), yticks=[20.40, 20.44, 20.48])
            else:
                ax.set(ylim=(31.34, 32.18), yticks=[31.4, 31.6, 31.8, 32.0])
        else:
            ax.set(ylim=(0, .292), yticks=[0, .1, .2])
        set_labels(ax, "跟隨車位置", "最小淨車距 (m)" if gap else "峰值車距誤差 (m)")
    legend_strip(fig, fleet_keys())
    return fig


def speed_plot(traces, v0):
    fig, axes = panel_grid(two_tunings())
    for ax, tune in zip(axes, TUNING):
        ordered = traces["O"+tune]
        t = ordered["t"]
        ax.plot(t, v0+ordered["dv"][:, 0], color=LEADER[0], ls=LEADER[1], lw=.88)
        for group in ("O", "A"):
            color, style, _, _ = FLEET[group]
            ax.plot(t, v0+traces[group+tune]["dv"][:, 4], color=color, ls=style, lw=1.28)
        ax.plot(t, v0+ordered["dv"][:, 9], color=GRAPHITE, ls=":", lw=1.38)
        ax.set(xlim=(8, 41), ylim=(21.65, 25.35), xticks=[10, 20, 30, 40],
               yticks=[22, 23, 24, 25])
        set_labels(ax, "時間 (s)", "車速 (m/s)")
    legend_strip(fig, [key("領航車", *LEADER),
                       key("F4 前快後慢", BLUE), key("F4 快慢穿插", WARM, "--"),
                       key("F9 兩排列重合", GRAPHITE, ":")])
    return fig


def mismatch_plot(mismatch):
    fig, axes = panel_grid(["末車速度擾動", "跟隨車平順性"])
    for tune, (color, style) in TUNING.items():
        run = mismatch[mismatch.tune == tune].sort_values("tau_uniform")
        for ax, field in zip(axes, ("tail_L2", "j_peak")):
            ax.plot(run.tau_uniform, run[field], color=color, ls=style,
                    marker="o" if tune == "N" else "s", ms=3.3, mfc="white", mew=.85)
    reference(axes[0], 1)
    axes[0].set(ylim=(.69, 1.72), yticks=[.8, 1.0, 1.2, 1.4, 1.6])
    axes[1].set(ylim=(-.1, 13.8), yticks=[0, 4, 8, 12])
    for ax, label in zip(axes, ("頭尾 L₂ 比", "峰值 |j| (m/s³)")):
        ax.set(xlim=(.10, .60), xticks=[.1, .2, .3, .4, .5, .6])
        set_labels(ax, "共同時間常數 τ (s)", label)
    legend_strip(fig, tune_keys())
    return fig


def reference_summary(pulses, p):
    fig, axes = panel_grid(["正向平均加速度（2 s）", "負向平均加加速度（1 s）"])
    for ax, field, limit, unit in zip(axes, ("a2_pos", "j1_neg"), (p["acc_ref"], p["negjerk_ref"]),
                                      ("m/s²", "m/s³")):
        reference(ax, limit)
        for idx, (tune, (color, style)) in enumerate(TUNING.items()):
            run = pulses[pulses.tune == tune].set_index("group").loc[["H", "O", "A"]]
            ax.plot(np.arange(3)+(idx-.5)*.19, run[field], ls="none", color=color,
                    marker="o" if tune == "N" else "s", ms=4.5,
                    mfc="white" if tune == "N" else color, mew=1)
        ax.set(xlim=(-.45, 2.45), xticks=[0, 1, 2], xticklabels=["H", "O", "A"],
               ylim=(0, limit*1.10), yticks=np.arange(0, limit+.01, .5))
        set_labels(ax, "車隊配置", "最大平均量 (" + unit + ")")
    legend_strip(fig, [key(TUNE_LABEL["N"], GRAPHITE, "none", "o"),
                       key(TUNE_LABEL["C"], BLUE, "none", "s", filled=True),
                       key("高速參考值", REF, "--")])
    return fig


def headway_plot(sweep, selected):
    fig, axes = panel_grid(["固定標稱增益", "固定覆蓋增益"], height=57)
    for ax, tune in zip(axes, TUNING):
        for lag, color, style in LAGS:
            run = sweep[(sweep.tune == tune) & np.isclose(sweep.tau, lag)].sort_values("h")
            ax.plot(run.h, run.gain_grid, color=color, ls=style)
        h = selected.loc[selected.tune == tune, "h"].item()
        reference(ax, h, vertical=True)
        ax.set(xlim=(.60, 2.40), ylim=(.92, 2.20), xticks=[.6, 1.2, 1.8, 2.4],
               yticks=[1, 1.4, 1.8, 2.2])
        set_labels(ax, "車頭時距 h (s)", "最大相鄰速度增益")
    legend_strip(fig, [key(f"τ = {lag:g} s", color, style) for lag, color, style in LAGS])
    return fig


def diagnostics_plot(poles, costs):
    fig, axes = panel_grid(["閉迴路極點", "延伸增益網格"], height=53)
    for tune, (color, style) in TUNING.items():
        for ax, frame, x, y in [(axes[0], poles, "tau", "alpha"), (axes[1], costs, "kp", "J")]:
            run = frame[frame.tune == tune].sort_values(x)
            ax.plot(run[x], run[y], color=color, ls=style, marker="o" if tune=="N" else "s",
                    ms=2.8, mfc="white", mew=.7)
    reference(axes[0], 0)
    axes[0].set(ylim=(-1.0, .055), yticks=[-1, -.75, -.5, -.25, 0],
                xlim=(.08, .62), xticks=[.1, .2, .3, .4, .5, .6])
    axes[1].set(xlim=(1.2, 10.3), xticks=[2, 4, 6, 8, 10])
    set_labels(axes[0], "執行器時間常數 τ (s)", "最大極點實部 (s⁻¹)")
    set_labels(axes[1], "比例增益  " + "kₚ" + " (s⁻²)", "訓練代價 J")
    legend_strip(fig, tune_keys())
    return fig


def harmonic_plot(fits):
    fig, axes = panel_grid(["相鄰速度增益", "相鄰相位差"])
    for tune, (color, style) in TUNING.items():
        run = fits.query("group == 'O' and tune == @tune and i == 9").sort_values("Hz")
        for ax, model, fit in zip(axes, ("adj_gain_theory", "adj_phase_theory_deg"),
                                  ("adj_gain", "adj_phase_deg")):
            ax.plot(run.Hz, run[model], color=color, ls=style)
            ax.plot(run.Hz, run[fit], ls="none", color=color, marker="o" if tune=="N" else "s",
                    mfc="white", mew=.9, ms=3.4)
    for ax, label in zip(axes, ("振幅比", "相位 (°)")):
        ax.set(xlim=(.035, .515), xticks=[.05,.15,.25,.35,.5])
        set_labels(ax, "頻率 (Hz)", label)
    legend_strip(fig, tune_keys()+[key("時域擬合", INK, "none", "o")])
    return fig


def follower_key(i):
    return key(f"F{i+1}", *FOLLOWERS[i], width=1.08)


def pulse_plot(code, y, v0):
    fig, axes = panel_grid(["車速", "淨車距", "車距誤差", "加速度", "加加速度",
                            "命令加速度"], height=113, rows=3)
    t = y["t"]
    # Keep every sample of the documented 8–42 s detail view.
    inside = (t >= 8) & (t <= 42)
    signals = (v0+y["dv"][:, 1:], y["gap"], y["e"], y["a"], y["j"], y["u"])
    for index, (ax, series, unit) in enumerate(zip(axes, signals, (
            "車速 (m/s)", "淨車距 (m)", "誤差 (m)", "加速度 (m/s²)",
            "加加速度 (m/s³)", "命令 (m/s²)"))):
        for i, (color, style) in enumerate(FOLLOWERS):
            ax.plot(t[inside], series[inside, i], color=color, ls=style, lw=.88)
        ax.set(xlim=(8, 42), xticks=[10,20,30,40])
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4, steps=[1,2,2.5,5,10]))
        ax.set_ylabel(unit)
        if index < 4:
            ax.tick_params(axis="x", labelbottom=False)
        else:
            ax.set_xlabel("時間 (s)")
    axes[0].plot(t[inside], v0+y["dv"][inside, 0], color=LEADER[0], ls=LEADER[1], lw=.96)
    axes[0].set(ylim=(21.7,25.4), yticks=[22,23.5,25])
    legend_strip(fig, [key("領航車", *LEADER)] + [follower_key(i) for i in range(9)],
                 columns=10)
    return fig


def window_plot(y, p):
    fig, axes = panel_grid(["正向平均加速度（2 s）", "負向平均加加速度（1 s）"], height=56)
    t = y["t"]
    v = y["dv"][:, 1:] + p["v0"]
    for ax, series, T, sign, limit, label in zip(
            axes, (v, y["a"]), (p["acc_window"],p["jerk_window"]), (1,-1),
            (p["acc_ref"],p["negjerk_ref"]), ("正向平均量 (m/s²)", "負向幅值 (m/s³)")):
        n = round(T/p["dt"])
        if not np.isclose(n*p["dt"], T):
            raise ValueError("The time step does not tile the averaging window.")
        speed_windows = np.lib.stride_tricks.sliding_window_view(v, n+1, axis=0)
        valid = speed_windows.min(axis=-1) > p["iso_min_speed"]
        mean = np.maximum(sign*(series[n:]-series[:-n])/T, 0)
        mean[~valid] = np.nan
        shown = (t[n:] >= 8) & (t[n:] <= 42)
        for i, (color, style) in enumerate(FOLLOWERS):
            ax.plot(t[n:][shown], mean[shown, i], color=color, ls=style, lw=.97)
        reference(ax, limit)
        ax.set(xlim=(8,42), xticks=[10,20,30,40], ylim=(-.03,limit*1.10),
               yticks=np.arange(0,limit+.001,.5))
        set_labels(ax, "時間 (s)", label)
    legend_strip(fig, [follower_key(i) for i in range(9)], columns=9)
    return fig


def save_figure(fig, name, output, audit_dir):
    fig.canvas.draw()
    if audit_dir is not None:
        from audit_panel_alignment import require_matplotlib_panel_alignment
        require_matplotlib_panel_alignment(
            fig, require_panel_labels=True, tolerance_pt=1.5, gutter_tolerance_pt=1.5,
            strict=True, json_out=audit_dir / (name+".alignment.json"))
        fig.savefig(audit_dir / (name+".svg"))
    if name in PAPER_FIGURES:
        fig.savefig(output / "report/figures" / (name+".pdf"), metadata={"Title":name,"Creator":"Matplotlib"})
    if name not in ("local_gaps", "window_means"):
        fig.savefig(output / "figures" / (name+".png"), dpi=600)
        if audit_dir is not None and name not in PAPER_FIGURES:
            fig.savefig(audit_dir / (name+".pdf"))
    plt.close(fig)


def main():
    parser = ArgumentParser(description="Draw the ACC report figures from archived numerical outputs.")
    parser.add_argument("--output", type=Path, default=ROOT, help="Root for figures/ and report/figures/")
    parser.add_argument("--audit-dir", type=Path, help="Write panel alignment, editable SVGs and supplementary audit PDFs")
    args = parser.parse_args()
    for directory in (args.output/"figures", args.output/"report/figures"):
        directory.mkdir(exist_ok=True, parents=True)
    if args.audit_dir is not None:
        args.audit_dir.mkdir(exist_ok=True, parents=True)
    configure_type()
    p = json.loads((ROOT / "protocol.json").read_text(encoding="utf8"))
    fits, pulses, vehicles = (load_table(n) for n in ("sine_fit", "pulse_matrix", "vehicles"))
    traces = {group+tune:pulse_data(group+tune) for tune in TUNING for group in FLEET}
    plots = [
        ("01_frequency", frequency_plot(fits)),
        ("02_position", position_plot(vehicles)),
        ("03_speed", speed_plot(traces, p["v0"])),
        ("04_mismatch", mismatch_plot(load_table("mismatch"))),
        ("05_reference", reference_summary(pulses, p)),
        ("06_headway", headway_plot(load_table("headway_sweep"), load_table("selected"))),
        ("07_diagnostics", diagnostics_plot(load_table("poles"), load_table("posthoc_kp"))),
        ("08_harmonic", harmonic_plot(fits)),
        ("local_gaps", position_plot(vehicles, gap=True)),
        ("window_means", window_plot(traces["HN"], p)),
    ]
    plots.extend(("pulse_"+code, pulse_plot(code,y,p["v0"])) for code,y in traces.items())
    for name, fig in plots:
        save_figure(fig, name, args.output, args.audit_dir)
    print(f"Rendered {len(PAPER_FIGURES)} report figures and 14 PNGs.")


if __name__ == "__main__":
    main()

