from buildreport26 import *
keys.update({'FC':Y/'firstC/MANIFEST.json','CPUPASS':X/'cpuCpass.txt','CPUC':Y/'firstC/wf24/control24.py','OC':Y/'coordC/event26.json','SC':Y/'coordC/registrarC2.py','BC':W/'C2/bridge26.py','QC':X/'quantC_01.txt','HPD':Y/'hp/disk26.py','HPC':X/'hpCpass.txt'})
used={}
def ref(m):
 z=''
 for i in m[1].split():
  f=keys[i].resolve()
  z+='['+used.setdefault(f,'C%03d'%(len(used)+1))+']'
 return z
body=t(X/('prose26'+sys.argv[1]+'.txt')).replace('@POINTS@','\n'.join(lines)).replace('@BANDS@','\n'.join(bands)).replace('@SIDE@','\n'.join(desc))
s=re.sub(r'\{([A-Z0-9 ]+)\}',ref,'# CL1326 · 五模型实收与交卡安排 {G V}\nTier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.\nAction: none\n\n科研（10） · '+datetime.datetime.now().astimezone().strftime('%Y-%m-%d %H:%M')+' 台北 · CL635 research-core 与 research-analysis · v6 {Q26 Q27}\n\n'+body)
assert 'AutoBot WOMD 单次替换 S 相对同信息输出修正 N6 的 W2' in s
s+='\n\n'+chr(96)*3+'claims\n'+'\n'.join(f'{v} | sha | T5\\{f.relative_to(T)} | {h(f)}' for f,v in used.items())+'\n'+chr(96)*3+'\n'
out=Y/('SUMMARY_CL1326_'+sys.argv[1]+'.md')
put(out,s)
print('draft',out.name,h(out))
code=run([sys.executable,'-B','cl958_reviewer_tools_v6/r3/gate_all.py',str(out),'--t5',str(T),'--expect-sha',h(out)]).returncode
if code:sys.exit(code)
fullcheck(out)
print('receipt',h(out.with_name('CLAIMS_'+out.stem+'.txt')))
