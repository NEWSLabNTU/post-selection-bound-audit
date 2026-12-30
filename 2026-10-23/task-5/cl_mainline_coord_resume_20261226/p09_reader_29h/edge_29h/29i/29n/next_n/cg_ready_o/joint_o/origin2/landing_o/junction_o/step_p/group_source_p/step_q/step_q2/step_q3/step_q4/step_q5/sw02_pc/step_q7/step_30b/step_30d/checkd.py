"""PC-only lifetime check. Three empty ordinal slots. No service or system identities."""
import ast
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import types

home = Path(__file__).resolve().parent
rec = home/'records'
sha = lambda data: hashlib.sha256(data).hexdigest()
slots = ('1','2','3')


def note(*items):
    print(*items, file=report, flush=True)


def check(name, seen, expected):
    note(name, 'observed', seen, 'expected', expected)
    if seen != expected:
        raise ValueError(name)


class Marks:
    def __init__(self, pc, key):
        self.pc = pc
        self.key = key
        self.seen = set()

    def poll(self):
        for word in ('ready','armed','fault','drained','bye'):
            if word not in self.seen and (self.pc.root/(self.key+word[0])).exists():
                self.seen.add(word)
                self.pc.event(word, self.key)
                return word
        return None

    def send(self, word):
        item = {'go':'g', 'retire':'t', 'stop':'s'}[word]
        self.pc.event(word, self.key)
        (self.pc.root/(self.key+item)).touch(exist_ok=False)

    def close(self):
        pass


class Empty:
    def __init__(self, directory, mode):
        self.root = directory
        directory.mkdir()
        self.mode = mode
        self.jobs = {}
        self.events = []

    def event(self, word, slot=''):
        self.events.append(word+slot)
        note(self.mode, word, slot)

    def begin(self):
        return True

    def start(self, key):
        with (self.root/(key+'o')).open('xb') as out, (self.root/(key+'e')).open('xb') as err:
            job = subprocess.Popen([sys.executable, '-IBS', '-X', 'utf8', str(home/'blank.py'),
                                    key, self.mode],cwd=self.root, stdin=subprocess.DEVNULL,
                                   stdout=out,stderr=err,close_fds=True,
                                   creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        self.jobs[key] = job
        note(self.mode, 'own empty process', key, job.pid)
        return job, Marks(self, key)

    def bind(self, jobs):
        return self.jobs == jobs

    def healthy(self):
        return not (self.root/'off').exists()

    def open_group(self):
        self.event('open')
        (self.root/'on').touch(exist_ok=False)
        return True

    def block(self):
        self.event('block')
        (self.root/'off').touch(exist_ok=False)
        return True

    def cut(self):
        self.event('cut')
        return True

    def stop_owned(self, key, job):
        if self.jobs[key] is not job:
            raise ValueError('ownership')
        self.event('forced',key)
        if job.poll() is None:
            job.terminate()
        return True

    def retain(self, pending):
        self.event('retain')
        return not pending

    def finish(self, codes):
        self.event('finish')
        return list(codes.items()) == [('3',0),('2',0),('1',0)]


def exercise(i, mode, want, turns):
    pc = Empty(rec/str(i),mode)
    result = None
    try:
        result = m._cycle(pc,slots,20,4)
    except m.Hold as e:
        note(mode,'hold',str(e))
        check('confirmed stop',str(e),'stop group')
    finally:
        actual = [p.poll() for p in pc.jobs.values()]
        note(mode,'actual exits',actual)
    check(mode+' codes',actual,want)
    check('empty streams',[(pc.root/(k+t)).stat().st_size for k in slots for t in 'oe'],[0]*6)
    log = pc.events
    check('retire order',[s for s in log if s.startswith('retire')],['retire'+k for k in turns])
    check('forced stops',[s for s in log if s.startswith('forced')],[])
    check('opened',log.count('open'),int(mode!='early'))
    if mode!='early':
        check('before opening',sorted(log[:log.index('open')]),
              sorted(w+k for w in ('ready','go','armed') for k in slots))
    if turns:
        check('barrier',sorted(s for s in log[:log.index('retire3')] if s.startswith('drained')),
              ['drained1','drained2','drained3'])
    if mode=='ok':
        check('return',list(result.items()),[('3',0),('2',0),('1',0)])
        check('exit confirmations',log[-7:],['retire3','bye3','retire2','bye2','retire1','bye1','finish'])
        check('no fault',log.count('block'),0)
    else:
        check('held',result,None)
        check('stop before fanout',log[-6:],['block','stop1','stop2','stop3','cut','retain'])
        check('no finish',log.count('finish'),0)
        check('confirmed halts',[(pc.root/(k+'h')).exists() for k in slots],[v==9 for v in want])


with (rec/'run').open('x',encoding='utf8') as report:
    rows=(rec/'i').read_text(encoding='utf8').splitlines()
    pins={}
    for row in rows[:23]:
        n,kind,pin,path=row.split(' ',3)
        n=int(n)
        raw=Path(path).read_bytes()
        pins[n]=sha(raw)
        check(n,pins[n],pin)
        if n in (2,8,10,13,16,18,20):
            lines=raw.decode('utf-8-sig').splitlines()
            check(('receipt',n),lines[1],'draft sha256 after fill: '+pins[n-1])
            check(('gate',n),lines[-1],'RESULT: PASS')
    source=(home/'watch30d.py').read_bytes()
    check('monitor',sha(source),pins[21])
    m=types.ModuleType('only_cycle')
    exec(compile(source,'watch30d.py','exec'),m.__dict__)
    for line in rows:
        if line.startswith('>'):
            check(line,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',line,re.I),[])
    for path in ('watch30d.py','blank.py','checkd.py'):
        calls=sorted({ast.unparse(n.func) for n in ast.walk(ast.parse((home/path).read_bytes()))
                      if isinstance(n,ast.Call)})
        note(path,'direct',calls)
        check(path+' process and destructive primitives',
              [s for s in calls if re.search(r'\b(unlink|remove|rmtree|rename|kill|terminate|Popen|chmod|chown)\b',s)],
              ['job.terminate','subprocess.Popen'] if path=='checkd.py' else [])
    exercise(0,'ok',[0,0,0],'321')
    exercise(1,'early',[9,0,9],'')
    exercise(2,'fail',[9,23,9],'')
    exercise(3,'loss',[9,9,9],'')
    exercise(4,'late',[9,24,0],'32')
    note('End of empty-process checks only.')
