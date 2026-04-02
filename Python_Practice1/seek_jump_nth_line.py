import os

def jump(filename,n):
    f=open(filename,'r')
    lines=f.readlines()

    #print(lines[1])

    line_offset=[]
    offset=1

    for line in lines:
        line_offset.append(offset)
        offset+=len(line)
    print(line_offset)



    print(f.seek(0))
    return f.seek(line_offset[n])



r=jump('list1.txt',2)
print(r)

