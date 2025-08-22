import calculator.simplecalc
#import calculator.scientifcalc
import calculator.advancecalc


#from calculator.simplecalc import calc_addnum
from calculator.scientifcalc import square

print(calculator.simplecalc.calc_addnum(10,20))
print(calculator.simplecalc.calc_subnum(12,23))
print(calculator.scientifcalc.square(20))


print(calculator.scientifcalc.cube(3))

print("========================")

import calculator.trignomentry.trigcalc as t

from calculator.trignomentry.trigcalc import getcosvalue

print(t.getcosvalue(30))