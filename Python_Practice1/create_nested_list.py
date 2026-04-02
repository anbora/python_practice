def nested_list(x):
    
    list=[]
    for i in range(x):
        if i==0:
            list.append(i)
        else: 
            list.append(nest(i,i))
    
    return list   

def nest(depth,value):
    if depth<=1:
        return value
    
    else:
        return [nest(depth-1,value)]
    
    
for n in range(7):
    list=nested_list(n)
    #print(list)
    
print(list)  


def flattening_list(list):
    new_list=[]
    for j in list:
        if type(j)==type([]):
            new_list.extend(flattening_list(j))
        else:
            new_list.append(j) 
    return new_list            
            
            
list1=flattening_list(list)

print(list1)               
        
          
        
        
            
    