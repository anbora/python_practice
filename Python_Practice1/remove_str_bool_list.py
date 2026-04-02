the_list = ["a", 2, 3, 1, False, [1, 2, 3]]


for i in the_list[:]:
    print(type(i))
    if type(i) in [bool,str,list]:
        print(i)
        the_list.remove(i)


print(the_list)

print(type(the_list[len(the_list)-1]))

str='treehouse'

L=list(str)
str2=''.join(L[:int(len(L)/2)]).lower() + ''.join(L[len(L)/2:]).upper()

print(str2)