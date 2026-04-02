class MyClass:
    def say_hello():
        print('hello')

my_obj = MyClass()

print(MyClass.say_hello)
print(my_obj.say_hello)

print(getattr(my_obj, 'say_hello'))

print(MyClass.say_hello())
#print(my_obj.say_hello()) #equivalent to saying MyClass.say_hello(my_obj)

print(my_obj.say_hello.__self__)
print(my_obj.say_hello.__func__)