from math import isqrt

def f(n):
    n = int(n)
    if n in dp:
        return True
    if n<2 or n%2==0:
        return False
    
    for i in range(3, isqrt(n)+1, 2):
        if n % i == 0:
            return False
    
    return True

dp = {2,3,5,7,11}
for _ in range(int(input())):
    n = input()

    if n==n[::-1]:
        if f(n):
            print(f"{n} is a prime number.")
        else:
            print(f"{n} is not a prime number.")
        continue

    if f(n):
        if f(n[::-1]):
            print(f"{n} is an emirp number.")
        else:
            print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")