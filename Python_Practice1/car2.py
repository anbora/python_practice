class car(object):
    
    color='Red'
    length=99
    __price=100000
    speed=70
    
    #tag=[]
    
    
    def __init__(self,color,length,price):
    #def __init__(self,*args):
        
        self.color=color
        self.length=99
        self.price=price
        self.tag=[]

        
    def add_tag(self,tagline):
        self.tag.append(tagline)    
        
a=car('green',1000,100)
b=car('yellow',900,90)


print(a.color)
print(b.price)
print(a.speed)



a.add_tag('Maruti 800')
b.add_tag('super car')

print(a.tag)
print(b.tag) #tag variable is shared by all the instances of the class









      