class Door(object):
    
    color='white'
    
    def __init__(self,num,state):
        self.number=num
        self.status=state
        
    def open(self):
        
        if self.status=='close':
            self.status=open
            print('door%d is open now' %self.number)
            
        elif self.status=='Locked':
            print("can't open")
        
        else:
            print("door%d is already  open" % self.number )   
            
    def lock(self,message):
        self.status='Locked'
        print(message)
        
        
class securitydoor(Door):
    color='Red'
    Locked=True
    
    def open(self,age):
    
        if age > 18:
            Locked=False
        #if not Locked:
            self.status='open'
            print('you are allowed to enter')
            Locked=True
            
        else:
            print('you are below 18,so locked')
            #raise error()
            
sdoor1=securitydoor(3,'open')
sdoor2=securitydoor(4,'close')

sdoor1.open(17)
sdoor2.open(25)

print(sdoor2.status)

class error(Exception):
    print('error occures')

print(id(sdoor1))
print(id(sdoor2))


                
            
        
    
    
            