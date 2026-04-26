n = int(input())

D = [tuple(map(int, input().split())) for _ in range(n)]
D.sort(key=lambda x: (x[0], x[1]))
for i in D:
    print(*i)