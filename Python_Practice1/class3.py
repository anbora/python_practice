class human:
    
    def __init__(self,name,gender):
        self.name=name
        self.gender=gender
    
    def speak_name(self):
        print('my name is %s')%self.name
        
me=human('anirban','M')
print(me.name)
print(me.gender)  

me.speak_name()      
        