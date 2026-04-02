class store(object):
    
    def __init__(self,string):
        
        self.str=string
        self.L=[]
        self.L.append(string)
        
    def add(self,string):
        self.L.append(string)
        
    def add_again(self,string):
        self.add(string)   
        
        
a=store('I')

a.add('love')

a.add_again('you')

print(a.L)      
             
        