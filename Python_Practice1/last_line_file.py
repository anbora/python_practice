import os

fh = open('F:\MY_Code\File_os_scripting\last.txt','r')
offs = -100
while True:
    fh.seek(offs,2)
    lines=fh.readlines()

    if len(lines)>1:
        print(lines[-1])
        last_line=lines[-1]
        print(last_line)
        break
    offs*=2

print(last_line)


