from lab import run
from check import check
import numpy as np
for i in range(1,6):
    run(i)
    check(i,'solutions')
for h in [1,4,20]:
    rows=run(5,hold=h)
    e=np.abs(np.rad2deg(rows[:,7]-rows[:,1]))
    print('hold, max error',h,e.max())
run(1,height=.8)
run(5,angle=-15)
print('All baselines passed')

