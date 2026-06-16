class Class1:
    def m(self):
        print("In Class1")

class Class2(Class1):
    def m(self):
        print("In Class2")

class Class3(Class1):
    def m(self):
        print("In Class3")

    def m2(self):
        print("In Class3 m2")

class Class4(Class3, Class2):
    def m(self):
        print("In Class4")
        super().m()

"""
MRO (Method Resolution Order) shows the order in which classes are searched when looking for a method.
In this case, it will show the order of Class4, Class3, Class2, and Class1.
"""
print(Class4.mro())
# print(Class4.__mro__)

obj = Class4()
obj.m()