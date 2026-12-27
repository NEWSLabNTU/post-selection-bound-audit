import json,io
p='records/main/level_override.json'; o=json.load(io.open(p,encoding='utf-8'))
for k in 'zhou2023batchcal shi2022knnprompt lipton2018disparity goswami2005brosna zhang2025parroting crosschannel2026 fujimoto2026ridge tiwari2021influence'.split(): o[k]='none'
io.open(p,'w',encoding='utf-8',newline='\n').write(json.dumps(o,indent=0))
