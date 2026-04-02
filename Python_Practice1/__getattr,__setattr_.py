class Dict(object):
    
    def __init__(self):
        self.data={'a':1,'b':5,'c':4}
        
    def __getattr__(self,key): 
        try:
            return self.data[key]
        except:
            return 'not found'
        
    def __setattr__(self,key,value):
        if key in self.data:
          #  raise ValueError,'Attempt to set read-only attribute ' + key
          print('not allowed to modify values')
        else:
            return super(Dict, self).__setattr__(key,value)   #to avoid recursion 
        
        
d1=Dict() 

print(d1.a) 

print(d1.d)

d1.d=3  

print(d1.d)  
d1.a=8
print(d1.a)     

b=[m for m in dir(str) if m.startswith('is')]
print(b)