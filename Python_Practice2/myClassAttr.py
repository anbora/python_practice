class MyClass:
    lang = 'Python'
    version = '3.6'

print(getattr(MyClass,'lang'))
MyClass.lang
print(getattr(MyClass,'x','N/A'))
setattr(MyClass,'version','3.7')
setattr(MyClass,'y','100')
print(getattr(MyClass,'y'))