class MyClass:
    language = 'python'

    def __init__(self, version):  #dunder init method helps in taking extra arg other than self by the class
        self.version = version

obj = MyClass('3.7') #it first cretes a empty namespace for the object and then if init is defined it calls obj.__init__('3.7')

print(obj.__dict__)
print(MyClass.__init__(obj, '3.7'))

print(obj.__dict__)