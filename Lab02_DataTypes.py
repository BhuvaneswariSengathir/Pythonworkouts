"""Dats Types

int – n:int = 10

A float in Python is an immutable data type that represents real numbers with decimal points,
supporting both positive and negative values.
supports 15 decimal points
float – score:float = 3.14

str – name: = "hello"


bool –  True, False

flag:bool = True

datatype conversions:
x = int("10")       # from str
y = int(3.7)        # from float → 3

Convert to float:
x = float("10.5")   # from str
y = float(5)        # from int → 5.0

Convert to str
x = str(123)        # from int → "123"
y = str(3.14)       # from float → "3.14"

Convert to bool
bool(0)      # False
bool(1)      # True
bool("")     # False
bool("hi")   # True

"""

n:int = 10

print(type(n))
r = 10
print(type(r))
n = "inceptez"
print(type(n))

#covert to integer
s = "450"
x = int(s)
print(x)

#Floatdatatype
#support upto 15 decimal points
f = 10.25
f1 = float(s)
print(f1)

### String

s1 = "incepts technologies"
s2 = 'incepts technologies'
s3 = "'incepts' technologie"
print(s3)
s4 ='"incepts" technologies'
print(s4)

s5 = "incepts \"technologies\""
print(s5)

