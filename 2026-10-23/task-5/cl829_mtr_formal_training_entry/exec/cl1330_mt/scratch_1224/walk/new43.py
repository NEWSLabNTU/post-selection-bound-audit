"""make_question43.py from make_question42.py: the short host names inside folder names go too; the cap is 128000 in the request and in the sender's own check."""
import sys
src, dst = sys.argv[1:]
t = open(src, encoding='utf-8').read()
def swap(old, new):
    global t
    n = t.count(old)
    print('observed', n, 'expected 1 |', old[:70])
    if n != 1:
        sys.exit('WRONG nothing written')
    t = t.replace(old, new)
swap("    t = t.replace('`/home`', '`[home]`')\n", "    t = t.replace('`/home`', '`[home]`').replace('from139', 'from_host2').replace('mtr_formal_241', 'mtr_formal')\n")
swap("(new / 'consult.py').write_bytes((HERE / 'consult.py').read_bytes())\n",
     "sender = (HERE / 'consult.py').read_bytes()\nif sender.count(b'max_output_tokens=100000') != 1:\n    sys.exit('WRONG cap in consult.py')\n"
     "(new / 'consult.py').write_bytes(sender.replace(b'max_output_tokens=100000', b'max_output_tokens=128000'))\n")
swap("reasoning=dict(effort='max'), max_output_tokens=100000,", "reasoning=dict(effort='max'), max_output_tokens=128000,")
swap("re.findall('newslab|thsxw|1000090', b)", "re.findall('newslab|thsxw|1000090|from139|formal_241', b)")
open(dst, 'x', encoding='utf-8', newline='\n').write(t)
