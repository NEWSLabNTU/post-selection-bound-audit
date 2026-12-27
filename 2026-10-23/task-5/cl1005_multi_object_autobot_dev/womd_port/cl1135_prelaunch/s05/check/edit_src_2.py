"""Before the first run: wait for the session's viewer (it looks once a second) after a mark; counts of cases as written."""
def sub(p, a, b):
    t = open(p, encoding='utf-8').read()
    assert t.count(a) == 1, (p, a)
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(a, b))


sub('src/chain_s05.sh', 'break; sleep 2; done; echo "marks in', 'break; sleep 2; done; sleep 3; echo "marks in')
sub('check/check_s05.py', "cases('P-4 exit report cases', s, 32)", "cases('P-4 exit report cases', s, 31)")
sub('check/check_s05.py', "cases('P-6 cases', s, 20)", "cases('P-6 cases', s, 19)")
