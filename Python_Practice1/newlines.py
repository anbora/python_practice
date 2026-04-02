import os

f=open('newlines.txt','r')
f1=open('lines.txt','w')

for line in f:
    lines=line.split('/\n')
    print(lines)
    for i in range(len(lines)):
        f1.write(lines[i])


f.close()
f1.close()
