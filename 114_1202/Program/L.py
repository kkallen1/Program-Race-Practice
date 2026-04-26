for _ in range(int(input())):
    n = int(input())
    d = list(map(int, input().split()))

    ans = d[0]
    now = d[0]
    for i in d[1::]:
        now = max(now+i, i)
        ans = max(ans, now)

    if ans > 0:
        print(f"The maximum winning streak is {ans}.")
    else:
        print('Losing streak.')