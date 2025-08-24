class Calculator():
    def addnum(self, a, b):
        return a + b

    def subnum(self, a, b):
        return a - b

    def mulnum(self, a, b):
        return a * b


c1 = Calculator()
print(c1.addnum(10,20))
print(c1.subnum(10,20))
print(c1.mulnum(10,20))

c2 = Calculator()
print(c2.addnum(10,20))
print(c2.subnum(10,20))
print(c2.mulnum(10,20))