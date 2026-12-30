from importlib import metadata
import sys
print('Python observed=',sys.version.split()[0], 'expected=Python 3')
print('numpy metadata observed=',metadata.version('numpy'),'expected=installed with quantile method')
