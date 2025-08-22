"""y , z= 5,4
if y>z:
    print("y is GreaterThan Z")
elif y==z:
    print("Y and Z both are Equal")
else:
    print("y is Lessthan Z")"""

"""Y= int(input("Enter the Value Y:"))
Z= int(input("Enter the Value Z:"))
if Y>Z:
    print("y is GreaterThan Z")
elif Y==Z:
    print("Y and Z both are Equal")
else:
    print("y is Lessthan Z")"""

"""X= input("Enter the Value X:")
Y= input("Enter the Value Y:")
if not(X.isnumeric() and Y.isnumeric()):
    print("Invalid Input ..Enter Integer value")
    exit(-1)

X=int(X)
Y=int(Y)

if X>Y:
    print(f"Greatest Value is{X}")
elif X < Y:
    print(f"Greatest Value is {Y}")
else:
    print("Both are Equal")"""
x = input("Enter Value1:")
y = input("Enter Value2:")
res = x if x>y else y
print(f"Greatest value {res}")

#print(f"Greatest value is X {x}") if x > y else print(f"Greatest value is Y {y}")

#print(f"Greatest value is {x}") if x > y else (print(f"Greatest value is {y}") if x < y else print("Both are equal"))

#name ="Inceptez"
name =""
name and print(f"Hello {name}")


