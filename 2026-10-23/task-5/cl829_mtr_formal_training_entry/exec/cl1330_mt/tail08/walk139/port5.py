"""On 139 only what the ruling's item 2 asks for: one synthetic stop started by the same interpreter with the original relative path, and the
actual 08B program on it (discipline v4, section F: rehearsals with stand-ins of production entries otherwise stay on the PC)."""
from edit_lib import edit,W
if __name__=='__main__':
    s=(W/'on139.py').read_text(encoding='utf-8');a=s.index("        for x in ('driver','diag','stage','clean'):");b=s.index("except BaseException as e:bad+=1")
    old=s[a:b]
    edit('on139.py',(old,"""        # The refusals that need no other host. The results of the first run are moved aside, nothing is deleted.
        q=top/'w/one/first';q.mkdir()
        for n in ('MT139-CL1311-08-a01.CL1330_08B','MT_CL1330_08B'):os.rename(top/'w/one/h'/n,q/n)
        step('cases',[W/'cases08b.py',top/'w/one',0,1],stdin='\\n'.join(('a card is visible','one program byte changed','unlisted program','common stop in the job','ticket names another classification','parent still alive','second start','diagnostic rewritten later, same bytes')))
"""))
    edit('send139.py',("It opens no real run folder, sends no signal to anything it did not start, deletes nothing and does not ask the card.","It opens no real run folder, sends no signal to anything it did not start and deletes nothing. The card is asked once, read only, at the start."),
     ("date -Is\ntest \"$(id -un)\" = thsxw\n","nvidia-smi -i 0 --query-gpu=index,uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader,nounits\ndate -Is\ntest \"$(id -un)\" = thsxw\n"),
     ("timeout -k 10 700 ","timeout -k 10 400 "),("timeout=800","timeout=500"))
    print('ok')
