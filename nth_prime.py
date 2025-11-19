def nth_prime(n):
    lis=[]
    for i in range(2, n*10):
        is_prime = True
        for j in range(2, int(i**0.5) + 1):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            lis.append(i)
            if len(lis) == n:
                return lis[-1]
n = int(input("nth prime to find: "))
print(f"The {n}th prime number is :",nth_prime(n))