l=[13,7,6,12]
#l[1:].sort()
print(l)
#l1=sorted(l[1:]) #sorted() returns a new list
#print(l1)

def NLE(l):
    l2=[]
    
    for i in range(len(l)):
        flag=1
        l1=sorted(l[i+1:])
        print(l1)
        for j in l1:
            if l[i]<j:
                l2.append(j)
                flag=0
                break
        if flag:
            l2.append(-1)
            
    #l2.append(-1)                
        
    return l2

print(NLE(l))
    

    