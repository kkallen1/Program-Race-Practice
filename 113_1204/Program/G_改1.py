m, n = map(int, input().split())
List = [[0]*m for _ in range(n)]
for i in range(m):
    L = [int(x) for x in input().split()]

    for j in range(n):
        List[j][i] = L[j]

for i in List:
    print(*i)