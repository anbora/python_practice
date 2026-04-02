class MyClass(object):
    lang = 'Python'
    version = '3.6'

    def hello(self):
        print('hello')


my_func = MyClass.__dict__['hello']
#print(my_func())
obj = MyClass()
getattr(obj, 'hello')() #this is also a way as how a class method can be called
print(list(MyClass.__dict__.items()))