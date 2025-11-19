def xylem(n):
    if n<10:
        return "phloem"
    last_digit=n%10
    temp=n
    while temp>=10:
        temp=temp//10
    first_digit=temp
    fl_sum=first_digit + last_digit
    mean_sum=0
    temp=n//10
    while temp>=10:
        mean_sum+=temp%10
        temp=temp//10
    if mean_sum==fl_sum:
        return "xylem"
    else:
        return "phloem"
n = int(input("Enter a number: ")) 
print(f"The number {n} is a {xylem(n)} number.")