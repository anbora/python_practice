def list_pass(list):
    list[len(list):]='ani'
    list.append(33)
    
    #print(list)
    return list

L=[x*2 for x in range(10)]
print(L)
c=list_pass(L)
#print(c)
print(L) #original list got modified

L[len(L):]='nbnb'
print L
