"""The run's folder is moved aside after a stop and the same line is given again."""
from base import *
here = folder('moved')
rel, pin = release(here)
call(rel, pin, 'prelabel')
call(rel, pin, '20261006')
print('labels opened', labels(here))
call(rel, pin, '20261006')
os.rename(here / 'root', here / 'root_kept')
print('root renamed to root_kept; the same line, the same release')
call(rel, pin, 'prelabel')
call(rel, pin, '20261006')
print('labels opened', labels(here))
