import math
from math import sqrt

from  Lab17_functionhireorderfunction import calculator

import Lab25_module

"""from Lab25_module import addnum,*
a = int(input("Enter Value1:"))
b = int(input("Enter Value2:"))
print(addnum(a,b))"""

a = int(input("Enter Value1:"))
b = int(input("Enter Value2:"))
print(Lab25_module.addnum(a,b))
print(Lab25_module.subnum(a,b))
print(Lab25_module.mulnum(a,b))
print(Lab25_module.count)

"""
built in modules: math, os
Custom module: created by us
Third party modules: using via pip
pip install pandas
"""

print("Square root:",math.sqrt(16))

print("Square root:", sqrt(25))


calculator(10,20,lambda a,b: a +b)