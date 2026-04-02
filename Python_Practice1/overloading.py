def fun(*arg):

    if len(arg)==1:
        sum=arg[0]
        sum+= 10
        return sum

    else:
        x=0
        for i in range(len(arg)):
            x+=arg[i]
        return x


print(fun(2,5,7))

print(fun(4))