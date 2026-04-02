# -*- coding: utf-8 -*-

class Car(object):
    """

    """

    color = 'Red'
    length = 999
    __make = 'Car'

    #
    # def __new__(cls, *args, **kwargs):
    #     # print "new", args
    #     # return Car.__new__(cls, *args, **kwargs)
    #     return super(Car, cls).__new__(cls, *args)
    #
    def __init__(self, color, length, make):
    #     print "init"
        self.color = color
        self.length = length
        self.__make = make

    def get_color(self):

        return self.color

    def get_make(self):
        # print self
        return self.__make


class MarutiCar(Car):

    def __init__(self, *args):
        # self.__make = 'Maruti'
        self.owner = args[3]
        super(MarutiCar, self).__init__(*args[:3]) # this is for python 2
        super().__init__(*args[:3]) # this is for python 3
        # if we do not use super here, we will have to manually call car class
        # as Car.__init__(self, args[0], args[1], args[2])

    def get_owner(self):
        return self.owner


class MarutiSwiftCar(MarutiCar):
    pass

c = Car('Red', 100, 'Car Type')
# print c.length
c.color = 'Blue'
c.length = 100
c1 = Car('Blue', 120, 'Car Type')
# print c.get_color()
# print c1.get_color()
print(c.get_make())
print(c1.get_make())

m_car = MarutiCar('White', 100, 'Maruti', 'Suzuki')
print(m_car.get_make())
print(m_car.owner)

# print(MarutiSwiftCar('w', 101, 'Maruti', '').owner)
