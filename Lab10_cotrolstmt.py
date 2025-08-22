#simple if condition
age =10
if age>18:
    print("you are eligible to vote")
else:
    print("you not are eligible to vote")

#temp = 25
temp = int(input("Enter the tempature:"))
if temp>=30:
    print("it is Hot day")
else:
    print("it is not hot day")

#if..elif..else

mark = int(input("Enter marks:"))
if mark>90:
    print("Grade A")
elif mark >70:
    print("Grade B")
elif mark >50:
    print("Grade c")
else:
    print("Grade D")

# nested if statement
"""is_member =True
bill_amt =int(input("Enter the bill amount:"))
dis_amt = 0
payment_type ="cash"
if is_member:
    if payment_type =="cash":
        if bill_amt>5000:
            dis_amt = bill_amt*10/100
        else:
            dis_amt = bill_amt*5/100
    elif payment_type =="UPI":
        dis_amt= bill_amt*2/100
else:
    print("Become a member to get a discount")
print("Bill Amount" ,bill_amt)
print("Discount Amount:",dis_amt)
print("Amount to pay:",bill_amt-dis_amt)"""

#if statement using ternary operator
tempeture = int(input("Enter the tempeture"))

#result = True if tempeture > 30 else False
print("Its a Hot Day") if tempeture > 30 else print("Its not Hot Day")

#find the greatest of 2 numbers using ternary operator
"""y=int(input("Enter the Value Y:"))
z=int(input("Enter the Value Z:"))"""
y=24
z=222
print("Y is greaterthan Z")if y>z else  print("Y lessthan Z ")
