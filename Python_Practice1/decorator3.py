def shout(wrapped):

    def inner(*args,**kwargs):
        print('BEFORE')
        ret=wrapped(*args,*kwargs)


    return inner