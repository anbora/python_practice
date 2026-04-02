

b=[m for m in dir(str) if m.startswith('is')]
#print(b)


print('sfdghfh')
s='437#'

def alphabets(s):
    flag=True
    for i in list(s):
        if ''.join(i).isalpha():
            print('True')
            flag=False
            break
    if flag:    
        print('False') 
        
           
def digit(s):
    flag=True
    for i in list(s):
        if ''.join(i).isdigit():
            print('True')
            flag=False
            break
    if flag:    
        print('False')
        
        

#any(i.isalpha() for i in s) 
digit(s) 
alphabets(s)        
c='6545454656'
print(any([i.isalpha() for i in c])) #