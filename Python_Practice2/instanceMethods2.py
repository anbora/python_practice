class MyClass:
    lang = 'Python'
    version = '3.6'

    def hello(obj, name):
        return f'hello {name}! I am {obj.lang}'

obj1 = MyClass()
obj2 = MyClass()

obj2.lang = 'java'

print(obj1.hello('ani'))
print(obj2.hello('ani'))
print(MyClass.hello(obj1,'guru'))