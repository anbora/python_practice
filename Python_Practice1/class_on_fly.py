def my_func():
    """class on fly"""
    pass

Class_name='A'
Class_parent=(object,)

method={'method':my_func}

A=type(Class_name,Class_parent,method)

print A
x=A()
print('x is an instance of class:',type(x).__name__)