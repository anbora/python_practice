class MyClass:
    lang = 'Python'
    version = '3.6'

    def hello(self):
        print('hello hi');
    
obj1 = MyClass()
print(MyClass.hello) #function calling
print(obj1.hello) #bound method calling
#print(MyClass.hello())
print(obj1.hello())
