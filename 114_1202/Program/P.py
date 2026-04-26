from math import isqrt

for _ in range(int(input())):
    n = int(input())

    ans = 0

    while n%2 == 0:
        ans += 2
        n //= 2
    
    for i in range(3, isqrt(n)+1, 2):
        while n%i == 0:
            ans += i
            n //= i
    
    if n!=1:
        ans += n

    print(ans)