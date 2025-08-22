"""
while <expression>:
    statements
"""

"""cnt = 1
while cnt<=10:
    print(f"Value:{cnt}")
    cnt=cnt+1
print("comleted")"""
"""n=5
cnt = 1
sum=0
while cnt<=n:
    sum=sum+cnt
    print(f"{cnt}+{sum}={cnt+sum}")
    cnt = cnt + 1
print(f"sumamation of {n} is {sum}")"""

X= input("Enter the Value X:")
Y= input("Enter the Value Y:")
while not(X.isnumeric() and Y.isnumeric()):
    print("Invalid Input ..Enter Integer value")
    X = input("Enter the Value X:")
    Y = input("Enter the Value Y:")


X=int(X)
Y=int(Y)

if X>Y:
    print(f"Greatest Value is{X}")
elif X < Y:
    print(f"Greatest Value is {Y}")
else:
    print("Both are Equal")