"""Offline only. Derive review items in memory and keep the entire previous edition intact."""
import difflib, hashlib, json

def h(data):
    return hashlib.sha256(data).hexdigest()

def canon(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

def swap(x, old, new, n):
    if x.count(old)!=n:
        raise ValueError('source template position')
    return x.replace(old,new)

def make(src, guard):
    result={}
    diff=[]
    contact=json.loads(src[897])
    receipt=json.loads(src[952])
    # An explicit input for route_7.site. No review or authorization issued here.
    contact['static1_only']=dict(name='STATIC1_12874.json',sha256=h(src[952]),number=receipt['number'])
    contact['preopen']=dict(original=h(src[897]),guard=h(guard),activation=None)
    def put(name,data,previous,oldname):
        result[name]=data
        diff.extend(difflib.unified_diff(src[previous].decode().splitlines(True),
                                        data.decode().splitlines(True),oldname,name))
        return h(data)
    for seed,step,adapter,link,tmpl,old in [
            ('06','01_s06_f3',8517,885,886,'entry_current_o.py'),
            ('07','03_s07_f3',891,895,896,'entry_707.py')]:
        item=contact['slots'][step]
        new='before_'+seed+'_b.py'
        launcher='link'+seed+'_b.py'
        name='WORKER_'+seed+'B.in.json'
        a=swap(src[adapter].decode(), '        api.settrace(None)',
            "        arm_before_open(api, g, files['scoring_entries']['sha256'])",1)
        a=a+'\n\n'+guard.decode()
        ap=put(new,a.encode(),adapter,old)
        oldpin=item['pins'].pop(old)
        item['pins'][new]=ap
        code=swap(src[link].decode(),old,new,1)
        code=swap(code,oldpin,ap,1)
        code=swap(code,item['entry'],launcher,2)
        lp=put(launcher,code.encode(),link,item['entry'])
        w=json.loads(src[tmpl])
        cmd=swap(w['worker_template'],item['entry'],launcher,2)
        w['worker_template']=swap(cmd,item['entry_pin'],lp,1)
        wp=put(name,canon(w),tmpl,item['worker_template'])
        item.update(entry=launcher,entry_pin=lp,worker_template=name,template_pin=wp)
    put('CONTACT_B.json',canon(contact),897,'CONTACT_7.json')
    result['records/preopen.diff']=''.join(diff).encode()
    return result
