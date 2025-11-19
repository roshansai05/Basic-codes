def palindomre(n):
    dup=n
    num=0
    while(n!=0):
        k=n%10
        num=num*10+k
        n=n//10
    if(dup==num):
        return "Palindrome"
    return "Not a palindrome"
n=int(input())
print(palindomre(n))

