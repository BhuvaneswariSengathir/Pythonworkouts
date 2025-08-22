"""lst = [10,2,3,41,5,6]
for i in lst:
    print(i)

for n in lst:
   # print("Even number:", n) if n % 2 == 0 else print("Odd number:", n)
    if n % 2==0:
        print("Even number:", n)
    else:
        print("odd number:", n)

fruits =("apple","kiwi","mango","papaya")
for f in fruits:
    print(f)
# to print index value
for i,f in enumerate(fruits):
    print("Index:",i,"value:",f)

for i in range(len(fruits)):
    print("Index:",i,"value:",fruits[i])"""
#===============================dict in loop=================================================
countries = {"India": "New Dehli", "China": "Deijing", "USA": "washington", "Australia": "Canberra"}
for l in countries.items():
    print(f"country:{l[0]},Capital:{l[1]}")

#===================set in loop=================
fruits ={"apple","kiwi","mango","papaya","kiwi"}
for f in fruits:
    print(f)