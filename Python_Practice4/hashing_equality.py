print(dir(object))

class Person:
    pass

p1 = Person()
p2 = Person()

print(hash(p1))
print(hash(p2))

class PersonNew:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, PersonNew) and self.name == other.name

pp1 = PersonNew('john')
pp2 = PersonNew('john')
pp3 = PersonNew('eric')

print(pp1==pp3)
print(pp1==pp2)