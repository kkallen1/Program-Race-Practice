for _ in range(int(input())):
    a, b= map(int, input().split())

    if a>b:
        a, b = b, a

    if not a&1:
        a += 1

    ans = 0
    for i in range(a, b+1, 2):
        ans += i
    
    print(ans)