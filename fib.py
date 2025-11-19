n = int(input())
if n<=0:
    print("Invalid Input")
else:
    a,b=0,1
    m=[]
    for _ in range(n):
        m.append(a)
        a,b=b,a+b
    print(m)
print()       

