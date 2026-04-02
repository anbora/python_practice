class MyClass:
    __class__= str

m = MyClass()

print(type(m),m.__class__) #using type is safer to know wat this instance belongs to

print(isinstance(m,MyClass))
print(isinstance(m,str)) #true as we messed around with __class__
print(isinstance(m,int))

class MyClass1:
    language='python'

my_obj = MyClass1()

print(MyClass1.__dict__)
print(my_obj.__dict__)
print(my_obj.language) #first it looks in its own instance dict , if not found then it looks for it in class dict

setattr(my_obj,'language','java')
print(my_obj.__dict__) #instance attribute after setting the attribute value in the instance
print(my_obj.language)
print(MyClass1.language)

other_obj = MyClass1()
print(other_obj.__dict__)
print(other_obj.language)