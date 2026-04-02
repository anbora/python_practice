

def flat_list(list):
    list1=[]
    print(list1)
    for word in list:
        if type(word)==type([]):
            print(word)
            list1.extend(flat_list(word))
            #print(new)
        else:
            list1.append(word)
    return list1            
list=[1,[2],[3,[4,5,[6,[7,8]]]]]  
list1=flat_list(list)
print(list1)          
        