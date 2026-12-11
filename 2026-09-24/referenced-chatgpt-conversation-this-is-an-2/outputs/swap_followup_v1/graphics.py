"""Small native SVG scientific plots; no plotting package required."""
from html import escape
import numpy as np


def header(w,h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<style>text{font-family:Arial,Helvetica,sans-serif;fill:#15394b;font-size:14px}.small{font-size:12px}.title{font-size:21px;font-weight:bold}</style>']


def write_figures(root,summary):
    directions=summary['directions']
    targets=('skillformer_v2','direct_wayformer')
    labels={'U_m':'Actual target gain U','E_m':'Excess over full random E',
        'E_fixed_out_m':'Fixed outgoing: incoming choice','E_fixed_in_m':'Fixed incoming: outgoing choice'}
    items=[]
    for target in targets:
        for key,label in labels.items():
            metric=directions['skillformer_v3->'+target]['conditional_controls'][key]
            items.append((target,label,metric))
    low=min(m['descriptive_recording_bootstrap_ci95'][0] for _,_,m in items)
    high=max(m['descriptive_recording_bootstrap_ci95'][1] for _,_,m in items)
    span=max(high-low,1e-6);low-=.12*span;high+=.12*span
    x0,x1=440,845
    pos=lambda x:x0+(x-low)/(high-low)*(x1-x0)
    svg=header(1120,525)
    svg.append('<text x="30" y="33" class="title">Top-5% transfer and conditional controls</text>')
    svg.append(f'<text x="30" y="58" class="small">{escape(summary["panel_label"])} | equal-scene mean; 2000 recording bootstrap draws</text>')
    svg.append(f'<line x1="{pos(0):.2f}" x2="{pos(0):.2f}" y1="85" y2="430" stroke="#8297a1" stroke-dasharray="4,4"/>')
    for j,(target,label,m) in enumerate(items):
        y=103+j*43;color='#008799' if target==targets[0] else '#c16633'
        lo,hi=m['descriptive_recording_bootstrap_ci95']
        svg.append(f'<text x="30" y="{y+5}">{escape(target)} | {escape(label)}</text>')
        svg.append(f'<line x1="{pos(lo):.2f}" x2="{pos(hi):.2f}" y1="{y}" y2="{y}" stroke="{color}" stroke-width="3"/>')
        svg.append(f'<circle cx="{pos(m["mean"]):.2f}" cy="{y}" r="5" fill="{color}"/>')
        svg.append(f'<text x="875" y="{y+5}" class="small">{m["mean"]:+.5f} [{lo:+.5f}, {hi:+.5f}]</text>')
    ticks=[t for t in np.linspace(low,high,5).tolist() if abs(pos(t)-pos(0.))>35.]
    for tick in sorted(ticks+[0.]):
        x=pos(tick)
        svg.append(f'<text x="{x:.2f}" y="456" text-anchor="middle" class="small">{tick:+.3f}</text>')
    svg+=['<text x="650" y="482" text-anchor="middle">Gain (m); positive = benefit relative to stated reference</text>',
        '<text x="30" y="509" class="small">Post-result supplementary diagnostics. Intervals descriptive, unadjusted. Conditional advantages are not additive.</text>','</svg>']
    (root/'conditional_controls.svg').write_text('\n'.join(svg),encoding='utf-8')
    svg=header(960,330)
    svg.append('<text x="30" y="33" class="title">Composition of centered swap-response variation</text>')
    svg.append('<text x="30" y="58" class="small">Mean of per-scene variance fractions; full balanced action domain</text>')
    colors=['#008799','#377eb8','#c16633'];names=['outgoing','incoming','pairing']
    for j,model in enumerate(('skillformer_v3','skillformer_v2','direct_wayformer')):
        y=92+j*55;x=235
        svg.append(f'<text x="30" y="{y+22}">{model}</text>')
        for name,color in zip(names,colors):
            metric=summary['within_model'][model]['measures'][name+'_variance_fraction']
            frac=metric['mean'] or 0.;width=frac*660
            svg.append(f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="32" fill="{color}"/>')
            if width>55:
                svg.append(f'<text x="{x+width/2:.2f}" y="{y+22}" text-anchor="middle" style="fill:white">{100*frac:.1f}%</text>')
            x+=width
    for j,(name,color) in enumerate(zip(names,colors)):
        x=235+j*220
        svg.append(f'<rect x="{x}" y="268" width="16" height="16" fill="{color}"/><text x="{x+24}" y="281">{name}</text>')
    svg+=['<text x="30" y="316" class="small">Pairing is a descriptive residual, not a causal interaction. See CSV for intervals, RMS and valid-scene denominators.</text>','</svg>']
    (root/'component_variance.svg').write_text('\n'.join(svg),encoding='utf-8')
