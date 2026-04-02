class A:
    def __init__(self):
        print("A's Constructor")

class B(A):
    def __init__(self):
        super().__init__()  # Calls A's constructor
        print("B's Constructor")

class C(A):
    def __init__(self):
        super().__init__()  # Calls A's constructor
        print("C's Constructor")

class D(B, C):  # Multiple inheritance
    def __init__(self):
        super().__init__()  # Calls the next class in MRO
        print("D's Constructor")

d = D()

'''Normally, you'd expect B to call A first since it's the first parent, but super() in B follows the MRO.

The MRO for D(B, C) follows:

D (current class)
B (first parent)
C (second parent)
A (common ancestor)
This means Python will execute the constructors in this order:
D → B → C → A

Since D(B, C) follows:

D → B → C → A
super().__init__() inside B.__init__() moves to the next class in MRO (C) instead of A.
C.__init__() then calls super(), which finally reaches A.
This is because super() doesn’t just mean “parent” but follows the method resolution order (MRO).'''