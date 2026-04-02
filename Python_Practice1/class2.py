class human:
    def __init__(self):
        self.name='Ankur'
        
def change_name(person):
    person.name='anirban'
    
aadmi=human()

print(aadmi.name)

change_name(aadmi)

print(aadmi.name)   #passing an object is always by pass by reference...
                   # it doesn't pass a copy...intead it passes the original piece            