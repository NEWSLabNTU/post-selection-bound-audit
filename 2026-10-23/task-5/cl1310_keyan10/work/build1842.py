from ctx10 import *
import difflib
for n,k in enumerate(['ZF02','ZZ10','ZZ05','YU28','ZS21'],9574):checklog(None,n,identify(k))
assert row('ZS08',3)==row('ZS12',3)==row('ZS16',3)=='2026-12-16 18:42:27'
assert sha(identify('YU07'))=='7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24'
assert sha(identify('ZB17'))=='df87433bf23871b8b7a41a59004df0893fb429c32a5602bf73b752c62d17465d'
def put(k,t):
 with identify(k).open('xb') as f:f.write(t.encode('utf8'))
def replace(t,a,b):
 assert t.count(a)==1,a
 return t.replace(a,b)
original=identify("YU07").read_text()
run=replace(original,'if [ -z "$pids" ] && [ "$avail" -ge 24000 ];','if [ "$avail" -ge 12952 ];')
put('ZS22',run)
put('ZS25',''.join(difflib.unified_diff(original.splitlines(True),run.splitlines(True),'run86.sh','run86_share.sh')))
s=identify('ZB17').read_text()
archive='before_shared_cl1310'
s=s.replace('before_nas_restore_cl1310',archive).replace('cl1310_nas_c06','cl1310_shared_c06').replace('RESUME_CL1310_NAS','RESUME_CL1310_SHARED')
s=replace(s,"2026-12-16 17:32:10",row('ZS08',3))
s=replace(s,'if tmux has-session -t "=cl1310_c06"',"""if tmux has-session -t '=cl1310_nas_c06' 2>/dev/null; then exit 46; fi
if tmux has-session -t "=cl1310_c06" """.rstrip())
for name in ['EXIT.txt','run.log','verified_inputs.log']:
 h=next(l.split()[0] for l in doc("ZS04") if l.endswith("  "+name))
 assert h+'  '+name in doc('ZS08') and h+'  '+name in doc('ZL52')
 old=next(l.split()[0] for l in doc('ZB17') if l.endswith('  '+name))
 s=s.replace(old,h)
s=replace(s,'test -z "$gpu"',"""test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12952""")
s=replace(s,'16:51:13+08:00','17:53:18+08:00')
s=replace(s,'exec 8>>process.lock',identify('ZF02').read_text()+'\nexec 8>>process.lock')
create="""cat > before_shared_cl1310/run86_share.sh <<'SHELL_SHARED'
"""+run+"SHELL_SHARED\n"+"echo '"+sha(identify('ZS22'))+"  before_shared_cl1310/run86_share.sh' | sha256sum -c -\nbash -n before_shared_cl1310/run86_share.sh\n"
s=replace(s,'cp -p run.log',create+'cp -p run.log')
s=replace(s,'exec /bin/bash ./run86.sh','exec /bin/bash ./before_shared_cl1310/run86_share.sh')
s=replace(s,'sha256sum before_shared_cl1310/{EXIT.txt,','sha256sum before_shared_cl1310/{run86_share.sh,EXIT.txt,')
assert s.split("<<'SHELL_SHARED'\n")[1].split('SHELL_SHARED\n')[0]==run
put('ZS23',s)
p=identify('ZB18').read_text().replace('cl1310_nas_c06','cl1310_shared_c06').replace('2135828','3203490').replace('RESUME_CL1310_NAS','RESUME_CL1310_SHARED')
put('ZS24',p)
print(identify("ZS25").read_text())
print('sha',sha(identify('ZS22')),sha(identify('ZS23')))
for i,l in enumerate(s.splitlines(),1):
 if 'cl1310' in l or 'uptime -s' in l or 'STOP certificate' in l or l.startswith("gpu=") or '12952' in l:print(i,l)
