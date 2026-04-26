from math import isqrt

for _  in range(int(input())):
    a, b= map(int, input().split())

    ans = 0
    for i in range(isqrt(a), isqrt(b)+1):
        if a<=i*i<=b:
            ans += 1
    
    print(ans)