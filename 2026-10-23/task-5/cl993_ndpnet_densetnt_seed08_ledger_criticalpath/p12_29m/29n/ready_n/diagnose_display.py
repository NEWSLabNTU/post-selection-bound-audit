from pathlib import Path
D=Path(__file__).resolve().parent
print((D/'display_k31_01.ps1').read_text(encoding='utf8').split('ForEach-Object')[-1])
print((D/'records/display_k31_01.post').read_text(encoding='utf8'))
