t = open('src/t_p6.sh', encoding='utf-8').read().split('fresh() {')[1]
body = t.split('\n', 2)[2]
print('say', body.count('; say '), 'same', body.count('; same '), 'echo OK lines', sum(l.lstrip().startswith('echo "') and 'echo OK' in l or 'echo "no_session: claim' in l for l in body.split('\n')))
