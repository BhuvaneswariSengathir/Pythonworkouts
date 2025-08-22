"""
Python Dictionary is an unordered sequence of data of key-value pair form.
It is similar to Map or hash table type.
Dictionaries are written within curly braces in the form key:value
Dictionary is a mutable datatype
Keys must be unique and immutable (e.g., strings, numbers, tuples).
Values can be of any data type and can be duplicated.
Syntax: {key: value, key: value}
"""

countries = {"India": "Bangalore"}

countries = {1: "Bangalore"}

print(countries)

empdata = {"empId":21,"empName":"Bhuvana", "empDesig": "Analyst", "Address":[174, "GokulNagar", "Hosur", "TN"]}

print(empdata)
marks = {"English":92, "Maths":67, "Science":78}
print(marks)


marks["Maths"] = 76
print(marks)

studinfo = [{"english": 90,"Maths": 89, "Science":78}, marks]

marks["English"]=78
print(studinfo)


countries = {"India": "Bangalore", "USA":"Washington"}
print(countries.keys())
print(list(countries.keys()))
print(list(countries.values()))
print(tuple(countries.values()))
print(list(countries))

countries["UK"] = "Berlin"
print(countries)

studinfo = {"stud1":{"english": 90,"Maths": 89, "Science":78},"stud2":{"english": 69,"Maths": 89, "Science":79}}
studinfo["stud1"]["social"]=87
studinfo["stud2"]["social"]=89
print(studinfo)
#that key not present in dict it will throw exception keyError
#print(countries["chinna"])
# to avoid that exception we use get method
print(countries.get("chinna"))
# if i want print customise msg add one more parameter
print(countries.get("chinna", "Not found"))

