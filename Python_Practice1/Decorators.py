def add_to_five(num):
    def inner():
        print(num+5) #num is in the scope of inner
    return inner

closure=add_to_five(8)

print(closure)

closure()


