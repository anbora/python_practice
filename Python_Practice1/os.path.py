import os

import sys

x=sys.argv[1]
if os.path.exists(x):
    print('exist')
    size=os.path.getsize(x)
    print(size)
else:
    print('doesnt exist')

y=os.path.abspath('.')
print('current directory:',y)