from sys import argv
print(argv)
filename = argv[0]
print("Frist Argument:",filename)

a = int(argv[1])
b = int(argv[2])
print(f"sum of {a} and {b} is {a+b}")