class MyClass2:

    language = 'python'
    def say_hello(self):
        print('hello')

    def say_name(self, name):
        return f'helloo {name} !! I am {self.language}'

my_obj = MyClass2()

print(my_obj.say_hello()) #equivalent to saying MyClass.say_hello(my_obj)

print(MyClass2.say_hello(my_obj))

print(MyClass2.say_hello(my_obj) == my_obj.say_hello())

print(my_obj.say_name('john'))

print(MyClass2.say_name(my_obj, 'john'))

my_java_obj = MyClass2()
my_java_obj.language = 'java'
print(my_java_obj.say_name('anirban'))
print(MyClass2.say_name(my_java_obj,'bora'))
