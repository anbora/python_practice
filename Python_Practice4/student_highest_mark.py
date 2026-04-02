marks = {"student1":[20,40,65],"student2":[35,40,50],"student3":[10,55,65]}
res = {}
for i,k in zip(marks.keys(),marks.values()):
    print(i)
    #print(k)
    l= sorted(k,reverse=True)
    print(l)
    #print(l[:2])
    x = sum(l[:2])
    res[i] = x
    #print(res)
   # marks[i] = sum(sorted(k,reverse=True)[:2])

print(res)
print(sorted(res,key=res.__getitem__,reverse=True)[:2])