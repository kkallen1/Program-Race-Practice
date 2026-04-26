from itertools import cycle

D = cycle('hello')
now = next(D)

n = input().lower()

ans = 0
for i in n:
    if ans == 5:
        break
    if now==i:
        now = next(D)
        ans += 1

if ans==5:
    print("YES")
else:
    print("NO")