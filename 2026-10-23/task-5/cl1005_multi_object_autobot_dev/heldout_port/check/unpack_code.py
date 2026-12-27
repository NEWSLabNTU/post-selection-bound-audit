import sys,re,base64,io,tarfile,hashlib,os
t=open('records/H1_CODE.txt',encoding='utf-8').read(); b=base64.b64decode(re.search(r'^TAR (\S+)',t,re.M).group(1))
z=tarfile.open(fileobj=io.BytesIO(b),mode='r:gz'); z.extractall('ref/server')
want={m.group(2):m.group(1) for m in re.finditer(r'^CODE (\w{64}) /home/thsxw/(\S+)',open('records/H1_READONLY.txt',encoding='utf-8').read(),re.M)}
bad=[k for k,v in want.items() if hashlib.sha256(open('ref/server/'+k,'rb').read()).hexdigest()!=v]
print(len(want),'files, different',bad); print([n for n in z.getnames() if not n.endswith('.py')])
