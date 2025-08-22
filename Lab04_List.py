"""
A List is a collection which is ordered and changeable/mutable.
In python lists are written with square brackets
"""
a = 10
b = 20
c = 30

n = [10, 20, 30]
print(type(n))

#List can store hetrogenous datatypes

n = ["spark", 100, 12.4, True]

print(n[0])

print(n[-1])

student = ["1011", "Bhuvana", 90, 89, 78]
print(student[2:])
print(student[-3:])

#List mutable
student[1] = int("123")
print(student)

student [1] = "prabhu"
print(student)


student.append("Bangalore")
print(student)

student.remove("Bangalore")
print(student)

student.pop(2)
print(student)

student.insert(2, 99)
print(student)

num = [88, 78, 32, 2, 54, 99]
print("Maximum value:", max(num))
print("Minimum value: ", min(num))
print("addtion of list", sum(num))

print(f"Minimum value={min(num)}")
lis1 = []
lis1.append("Tiger")
lis1.append("Elepant")
lis1.insert(1, "Lion")
print(lis1)

n = [12, 23, 54, 60, 5, 32]
print(len(n))
#sorting
print(sorted(n))

#reverse sorting
print(sorted(n, reverse = True))

empdata = [21, "Bhuvana", "Analyst", [174, "GokulNagar", "Hosur", "TN"]]

print(empdata[3][2])













