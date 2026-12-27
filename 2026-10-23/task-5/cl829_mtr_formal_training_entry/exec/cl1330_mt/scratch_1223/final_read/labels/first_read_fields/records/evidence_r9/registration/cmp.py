from pathlib import Path
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
print('records of the first pass, fixed copy against version 9:', {a: (W / 'ff9_rev1/fixed_right/seed' / a).read_bytes() == (W / 'ff9_t4/s06' / a).read_bytes() for a in ('F', 'C', 'F_product', 'F_statistics', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')})
