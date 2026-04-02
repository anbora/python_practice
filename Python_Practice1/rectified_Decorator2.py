


def count(func):

    def inner(*args,**kwargs):

        inner.counter+=1
        return func(*args,**kwargs)

    inner.counter=0

    return inner


@count
def myfunc():
    pass

myfunc()
myfunc()
myfunc()

print(myfunc.counter)