class name():
    pass

my_name1=name()
my_name2=name()
my_name3=my_name1

if my_name1 is my_name2:
    print('they point to same memory')
    
elif my_name3 is my_name1:
    print('my_name1 and my_name3 point to same memory')  
    
print(my_name1)
print(my_name2)
print(my_name3)

print(id(my_name1))
print(id(my_name2))
print(id(my_name3))

print(len(str(my_name1)))
hex_string=str(my_name1)[-11:-1]

print(hex_string)


     
    
    