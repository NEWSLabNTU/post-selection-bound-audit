from pathlib import Path
S = Path(__file__).resolve().parents[1] / 'site241'
t = (S / 'b03_look.sh').read_text('utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
one("date \"+%F %T\"; tail -n 30 console.txt | cut -c1-420; ls; cat pace\n", "date \"+%F %T\"; tail -n 4 console.txt | cut -c1-200; ls; cat pace\ngrep -ho '\"at\":\"[^\"]*\",\"attempt\":1,\"pid\":[0-9]*\\|\"step\":\"[^\"]*\"' run/*/root/admin/START_*.json 2>/dev/null | paste - - ; ls run/*/root/admin/ | grep 'HOLD\\|PRELABEL\\|EXIT\\|HANDED'\n")
one("            start = time.strftime('%m-%d %H:%M:%S', time.localtime(os.stat('/proc/%s' % p).st_mtime))\n",
    "            seen = [os.readlink('/proc/%s/fd/%s' % (p, f)) for f in os.listdir('/proc/%s/fd' % p) if os.path.lexists('/proc/%s/fd/%s' % (p, f))]\n            start = open('/proc/%s/stat' % p).read().rsplit(') ', 1)[1][0] + ' ' + (open('/proc/%s/wchan' % p).read() or '-') + ' ' + ' '.join(x[-60:] for x in seen if x.startswith('/home'))\n")
(S / 'b04_look.sh').write_text(t, 'utf-8', newline='\n')
print('ok')
