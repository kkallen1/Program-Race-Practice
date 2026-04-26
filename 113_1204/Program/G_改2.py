m, n = map(int, input().split())
List = [[x for x in input().split()] for _ in range(m)]
for i in zip(*List):
    print(*i, sep=" ")