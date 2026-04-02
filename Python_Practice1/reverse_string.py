def reverse_1(b):
    
    y=b.split()
    print(y)
    result=[]
    for word in y:
        result.insert(0,word)
    print(result)    
    return " ".join(result)

a='my name is anirban'
c=reverse_1(a)  
print(c)  