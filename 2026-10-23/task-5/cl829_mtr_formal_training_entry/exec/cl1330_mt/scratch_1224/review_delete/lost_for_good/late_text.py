import time, common_lost as K
r = [x for x in K.rows('inv_c.tsv')]
print('newest write on C', time.strftime('%F %T', time.localtime(max(x[2] for x in r))), 'newest creation', time.strftime('%F %T', time.localtime(max(x[3] for x in r))), 'of', len(r))
