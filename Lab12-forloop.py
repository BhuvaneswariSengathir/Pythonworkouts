"""
i=1
while i<=5:
    print("Learning Azure Bricks in inceptez", i)
    i=i+1
print("===============")
for i in range(5):
    print("Learning Azure Bricks in inceptez" ,i)

for i in range(1,5):
    print("Learning Azure Bricks in inceptez" ,i)

for i in range(1,10,2):
    print("Learning Azure Bricks in inceptez" ,i)

print("========================")
n= int(input("Enter Numer:"))
for i in range(1,n,3):
    print("Learning Azure Bricks in inceptez", i)"""

#find the sum of given number
m=int(input("Enter the value:"))
sum=0
for i in range(1,m+1):
    sum=sum+i
print(f"summation of {m} is {sum}")



#find factorial of given number
n= int(input("enter the value:"))
fct=1
for c in range (1,n+1):
    fct=fct*c
print(f"factorial of {n} is {fct}")

#Given number is prime or not
isprime = True
for counter in range(2,n):
    print("Value of counter is:", counter)
    if n % counter ==0:
        print("Given number is not prime")
        isprime=False
        break

print(f"The given number {n} is prime number {isprime}")