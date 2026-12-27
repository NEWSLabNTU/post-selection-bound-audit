"""Research 11, CL1329. CANDIDATE files of the DenseTNT E9 special edition for the revised option
of 12-19 (tree E with D3 withdrawn). Nothing is installed or sent by this script.

The frozen originals stay where they are. The special edition is tree A with
  cl298/cl240_core.py, womdr/draws.py, cl1084_g/candidate/reader_r2.py   tree E bytes (unchanged here)
  cl298/menu28.c, cl298/menu28.so                                        new; the .so is built on the host
  k6r3/refit19.py                                                        tree A bytes (D3 withdrawn)
and the three files this script derives so that the entry's own digest gate (main.code(), called
by main.bind for every scope other than synthetic) admits exactly these bytes:
  dev35.tar.sha256          member lines of cl240_core.py, draws.py and projection_bindings.py
                            replaced; member lines of menu28.c and menu28.so added
  womdr/projection_bindings.py   CORE digest of cl298/cl240_core.py replaced (release binding)
  cl1257_main/main_candidate_CL1318.py   tree E main with menu28.c and menu28.so added to the
                            member list of code(), so the compiled library that cl240_core loads
                            is part of the code identity and a different library is refused
The digest of menu28.so depends on the compiler of the host: pass the digest of the library that
was built on that host (118 for the synthetic check; 241 for the run, by the original end).
Usage: python -B make_special_01.py <T5 root> <output folder (new)> <menu28.c sha256> <menu28.so sha256>
"""
import hashlib, sys
from pathlib import Path

T5, OUT, C_SHA, SO_SHA = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
assert all(len(x) == 64 and set(x) <= set('0123456789abcdef') for x in (C_SHA, SO_SHA))
A = T5 / 'cl1324_keyan10/dense/numeric_a02_r2/cl436_womd_reader_implementation'
DEV = A / 's12/records/cl885_candidate_and_A/candidate/dev35'
K = T5 / 'cl1329_keyan11/k6sim/treeC'
OLD = dict(core='00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
           draws='526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85',
           bind='411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c',
           table='76cbd8a2', main_e='516b670b6e14782f3091b91cc53d68f94a7714b998e9546fa475290cc64ba5f0')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


core = sha((K / 'files_D01/cl240_core.py').read_bytes())
draws = sha((K / 'files_D01/draws.py').read_bytes())
reader = sha((K / 'files_E01/reader_r2.py').read_bytes())
assert core.startswith('beca066f') and draws.startswith('edc4aee1') and reader.startswith('54ec7b5f')

raw = (DEV / 'womdr/projection_bindings.py').read_bytes()
assert sha(raw) == OLD['bind']
bind_text = once(raw.decode('utf-8'), "'cl298/cl240_core.py': '%s'," % OLD['core'], "'cl298/cl240_core.py': '%s'," % core)
bind_bytes = bind_text.encode('utf-8')

raw = (K / 'files_01/main_candidate_CL1318.py').read_bytes()
assert sha(raw) == OLD['main_e']
main_text = once(raw.decode('utf-8'), '"frozen/cl485_core.py","frozen/cl474_core.py"]:',
                 '"frozen/cl485_core.py","frozen/cl474_core.py","cl298/menu28.c","cl298/menu28.so"]:')
compile(main_text, 'main_candidate_CL1318.py', 'exec')
main_bytes = main_text.encode('utf-8')

raw = Path(str(DEV) + '.tar.sha256').read_bytes()
assert sha(raw).startswith(OLD['table']) and b'\r' not in raw
table = raw.decode('utf-8')
table = once(table, OLD['core'] + '  cl298/cl240_core.py\n', core + '  cl298/cl240_core.py\n')
table = once(table, OLD['draws'] + '  womdr/draws.py\n', draws + '  womdr/draws.py\n')
table = once(table, OLD['bind'] + '  womdr/projection_bindings.py\n', sha(bind_bytes) + '  womdr/projection_bindings.py\n')
assert table.endswith('\n') and 'menu28' not in table
table += C_SHA + '  cl298/menu28.c\n' + SO_SHA + '  cl298/menu28.so\n'
members = {line[66:]: line[:64] for line in table.splitlines()}
assert len(members) == 102 and members['cl298/menu28.so'] == SO_SHA

OUT.mkdir()
rows = ['file\ttree A sha256\tspecial edition sha256\twhere the special bytes come from']
for name, data, old, src in (
        ('dev35.tar.sha256', table.encode('utf-8'), sha(raw), 'this script: 3 member lines replaced, 2 added'),
        ('projection_bindings.py', bind_bytes, OLD['bind'], 'this script: CORE digest of cl298/cl240_core.py replaced'),
        ('main_candidate_CL1318.py', main_bytes, 'ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c',
         'tree E main (516b670b) with menu28.c and menu28.so added to the member list of code()')):
    with (OUT / name).open('xb') as f:
        f.write(data)
    rows.append('%s\t%s\t%s\t%s' % (name, old, sha(data), src))
rows += ['cl298/cl240_core.py\t%s\t%s\ttree E, k6sim/treeC/files_D01, unchanged' % (OLD['core'], core),
         'womdr/draws.py\t%s\t%s\ttree E, k6sim/treeC/files_D01, unchanged' % (OLD['draws'], draws),
         'cl1084_g/candidate/reader_r2.py\t1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd\t%s\ttree E, k6sim/treeC/files_E01, unchanged' % reader,
         'cl298/menu28.c\t(absent)\t%s\tCL1328 source, digest given on the command line' % C_SHA,
         'cl298/menu28.so\t(absent)\t%s\tbuilt on the host: gcc -O2 -mavx2 -ffp-contract=off -fopenmp -shared -fPIC menu28.c -o menu28.so -lm' % SO_SHA,
         'k6r3/refit19.py\t0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e\t0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e\ttree A bytes, D3 withdrawn']
with (OUT / 'SPECIAL_01.tsv').open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(rows) + '\n')
print('\n'.join(rows))
