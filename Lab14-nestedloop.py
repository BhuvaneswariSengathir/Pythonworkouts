#nested loop
for i in range (1,5):
    print(f"i vale:{i}")
    for j in range (1,5):
        print(f"\tj vale:{j}")
        for k in range(1, 5):
            print(f"\t\tk vale:{k}")
"""for i in range (1,5):
    for j in range(1,5):
        for k in range(1,5):
            print(f"i={i},\tj={j},\t\tk{k}")"""

n=5
for i in range(1,n+1):
   # print(f"{n}*{i}={n*i}")
    print(f"======Table:{i}========")
    for j in range(1, n+1):
        print(f"{i}*{j}={i*j}")

