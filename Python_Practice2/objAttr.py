class MyClass:
    lang = 'Python'
    version = '3.6'

myobj1 = MyClass()
myobj2 = MyClass()

myobj1.lang = 'java'

print(myobj1.lang, myobj2.lang)