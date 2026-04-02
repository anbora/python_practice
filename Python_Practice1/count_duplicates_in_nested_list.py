
def flat_list(list):
    list1=[]
    #print(list1)
    for word in list:
        if type(word)==type([]):
            #print(word)
            list1.extend(flat_list(word))
            #print(new)
        else:
            list1.append(word)
    return list1            
list=[1,[2,1],[3,[4,5,[6,[4,7,8]]]]]  
list1=flat_list(list)

L2=[[x,list1.count(x)] for x in set(list1) if list1.count(x)>1]
print(list1)
print(L2)          
        