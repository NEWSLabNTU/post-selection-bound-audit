s = open('remote/r4_fetch.sh', encoding='utf-8').read()
open('remote/r6_fetch_s02.sh', 'x', encoding='utf-8', newline='\n').write(s.replace('D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s01', 'D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02'))
