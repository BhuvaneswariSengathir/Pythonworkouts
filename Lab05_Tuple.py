"""
Tuple is another data type which is a sequence of data similar to list. But it is immutable.
Data in a tuple is written using parenthesis and commas.
"""
a = (10, 23, 34)

#Access element from the tuple
n = a[1]
print(n)

n = ("Spark", 100, 12.5, True)

#Access the value from the tuple
#To get the first element in the tuple
print(n[0])

print(n[-1])

studinfo = ("1011", "Bhuvana", 90, 89, 78)

print(studinfo[2:])
print(studinfo[-3:])

#studinfo[1] = "prabhu"
print(studinfo)

#tuple does not support add, remove, update

num = (88, 78, 32, 2, 54, 99)

print("maximum value :", max(num))

print("minimum value :", min(num))

print("sum of tuple :", sum(num))
empdata = (21, "Bhuvana", "Analyst", [174, "GokulNagar", "Hosur", "TN"])
print(empdata[3][1])

empdata = [21, "Bhuvana", "Analyst", (174, "GokulNagar", "Hosur", "TN")]

#empdata[3][2] = "bangalore"
print(empdata)

#convert tuple to list
studinfo = ("1011", "Bhuvana", 90, 89, 78)
studinfo1 = list(studinfo)
print(studinfo1)