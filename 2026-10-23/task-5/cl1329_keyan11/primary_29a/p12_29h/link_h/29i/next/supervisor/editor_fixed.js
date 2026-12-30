async()=>{
let src=load("src_supervise_p12.py").replace('    report = {}\n    calls = 0',"    admin = os.fdopen(fd, 'wb')\n    report = {}\n    calls = 0").replace("with os.fdopen(fd, 'wb') as stream:","with admin as stream:")
let add=eval(load('add'))
await add('supervise_p12_open.py',src)
for(let f of ['audit_child','standin_sup'])await add(f+'_open.py',load('src_'+f+'.py').replace('import supervise_p12 as s','import supervise_p12_open as s'))
}
