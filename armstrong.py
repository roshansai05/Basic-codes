def armstrong(n):
    length=(len(str(n)))
    temp=n
    num=0
    while(n!=0):
        k=n%10
        num=num+(k**length)
        n=n//10
    if(temp==num):
        return f"armstrong: {temp} "
    return f"Not armstrong: {temp}"
n=int(input())
print(armstrong(n))