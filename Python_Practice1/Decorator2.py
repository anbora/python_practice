import inspect

def logme(func):
    import logging
    logging.basicConfig(level=logging.DEBUG)


    def inner(*args,**kwargs):
        logging.debug("called {} with args {} and kwargs {}".format(func.__name__,args,kwargs))
        print('BEFORE')
        func(*args,**kwargs)

        print('AFTER')


    return inner

@logme
def add(x,y):
    print((x-y))

add(5,2)
print(add.__name__) #it is no more the same function...which is wrong

print(inspect.getfullargspec(add))

