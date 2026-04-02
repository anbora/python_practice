
class MySingleton(type):
    _instance={}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instance:
            cls._instance[cls]=super(MySingleton,cls).__call__(*args,**kwargs)
            cls.y=10

        return cls._instance[cls]



class my_func(object):
    __metaclass__ = MySingleton

x= my_func()
x.y=20

z=my_func()
print(z.y)