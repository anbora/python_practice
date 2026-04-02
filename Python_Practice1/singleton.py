class MySingleton(object):
    _instance=None

    def __new__(self, *args, **kwargs):
        if not self._instance:
            self._instance=super(MySingleton,self).__new__(self)
            self.y=10

        return self._instance

x=MySingleton()
print(x.y)
x.y=20
print(x.y)

z=MySingleton()
print(z.y)  #output is same as the instance x. so proves same instance

print(id(x))
print(id(z))  #as both ids are same, so these are same instance only

print('instance x is an instance of class:',type(x).__name__)