"""
A set is an unordered collection of items.
Set itself is mutable. We can add or remove items from it.
Every element is unique (no duplicates)
Every element inside a set must be immutable can’t put lists or dictionaries inside a set,
but you can put tuples, numbers, or strings).

In Python sets are written with curly brackets.
"""
a = {10,20,20,30,40,50,40}
print(a)

lis = [10,202,20,30,30,40,40,35,0,45,45]
#remove duplicates form list usig set
print(list(set(lis)))

tupa = (10,20,20,30,40,50,40)
#remove duplicates form tuple usig set
print(tuple(set(tupa)))
#it will thrown an exception unhashable type set can't contain mutable values
#a = {10,20,20,30,40,50,1.0, "Hello",(12,34,56), [10,202,20,30,30]}

a = {10,20,20,30,40,50,1.0, "Hello",(12,34,56),}
print(a)
a.add(55)
print(a)

#add multiple items
a.update([111, 222, 333])
print(a)

a = {10,20,20,30,40,50,1}
a.remove(10)
print(a)
"""a1 = {20,20,30,40,50,1.0}
#while using remove method element not in the set means it will throw exception
a1.remove(10)
print(a1)"""

a1 = {20,20,30,40,50,1.0}
#while using discard method element not in the set means it will not throw exception
a1.discard(10)
print(a1)

lst= [20,30,12,34,56,90,32,45,20,20,30]
lst=list(set(lst))
print(lst)

a = []#empty list
a =(10,20,20)

a = ()#tuple
a = (10,20,30)

a={}#dict
a={1:10,2:20,3:30}
print(type(a))

a1 = set() #set
if len(a1) == 0:
    print("No element")

a = {10,20,30}
print(type(a))
