from pathlib import Path
src = Path(__file__).with_name('edit_template.py').read_bytes().decode(); part = src[src.index("t = p.read_bytes().decode(); a = '@@TAIL@@'"):]
p = Path(__file__).resolve().parents[1] / 'template.md'; exec(part)
