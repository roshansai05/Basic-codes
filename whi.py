n=int(input())
def prime(n):
    if(n==2):
        return True
    else:
        for i in range(2,n):
            if(n%i==0):
                return False
            else:
                return True
if prime(n):
    print("Prime")
else:
    print("Not Prime")