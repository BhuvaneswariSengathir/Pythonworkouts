"""5!=1*2*3*4*5
output=120"""
n=5
cnt=1
fact=1
while cnt <=n:
    fact=fact*cnt
    cnt=cnt+1
    print(fact)
print(f"factorial of {n}={fact}")