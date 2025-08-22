"""a = int(input("Enter a value a:"))
b = int(input("Enter a value b:"))

c= a+b
print(c)
print(f"sum of {a} amd {b} is {c}")

a = input("Enter a value a:")
b = input("Enter a value b:")

a = int(a)
b = int(b)
c= a+b
print(c)"""

sid = input("Enter student id:")
if(sid.isnumeric()):
    sid = int(sid)
else:
    print("Invalid student Id or student Id should be Numeric")
    exit(-1)

sname = input("Enter student name:")
englishmark = int(input("Enter student English Mark:"))
sciencemark = int(input("Enter student Science Marks:"))
Mathsmark = int(input("Enter student Maths Marks:"))
totalmarks = englishmark + sciencemark + Mathsmark
print("Student Id:",sid)
print("Student Name:",sname)
print("Student English Mark:",englishmark )
print("Student Science Mark:",sciencemark)
print("Student Maths Mark:",Mathsmark)
print("Student Total Marks:",totalmarks)