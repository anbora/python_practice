L1=[5,3,[2],[8,4,6,1,7],[5,3,4,0,]]

L=[5,[6],3,[8,4,6,1,7],[5,3,4,0],1]

def sort_list(L):
    for i in L:
        if type(i)==list:
            i.sort()
        
    return L 
   
l=sort_list(L) 
print(l)  
print(sorted(l,key=lambda x:x[0] if type(x) == list else x))