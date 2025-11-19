def is_prime(k):
    for i in range(2,n):
        if(k%i==0):
            return None
        else:
            return k
def prime_sum(n):
    tot=0
    for i in range(n):
        if(is_prime(i)):
            tot+=i
    return tot
n = int(input())
print(prime_sum(n))

            
