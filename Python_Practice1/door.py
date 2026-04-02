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
        
        
class window(Door):
    pass
                    
door1=Door(1,'close')
print(door1.status)
door1.open()
Door.open(door1)

door2=Door(2,'open')
door2.open()
door2.lock('now it is locked')
door2.open()
            
print(id(door1.__class__))
print(id(door2.__class__))            
            
print(door2.color)  

Door.color='black'
 
print(door2.color)  