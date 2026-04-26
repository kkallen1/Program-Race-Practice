dp = [1, 2]

for _ in range(int(input())):
    a, b= map(int, input().split())

    if a>b:
        a, b = b, a

    while dp[-1]<=b:
        dp.append(dp[-1]+dp[-2])

    ans = 0

    for i in dp:
        if i > b:
            break
        if a<=i<=b:
            ans += 1
    
    print(ans)