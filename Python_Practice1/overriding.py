class Person(object):

    def __init__(self,age,first,last):
        self.firstname=first
        self.lastname=last
        self.age=age


    def __str__(self):
        return self.firstname + " " + self.lastname + "," + str(self.age)
    
    
class me(Person):
    
    def __init__(self,age,first,last,company):


        super(me, self).__init__(age,first,last)   #overriding the init method of super class(person)
        self.organisation=company

    def __str__(self):
        return super(me, self).__str__() + " works at " + self.organisation


x=Person(40,'Micheal','Blanc')
y=me(26,'Anirban','Bora','Aricent')

print(x)
print(y)


