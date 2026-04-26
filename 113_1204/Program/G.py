List = []
r, c = map(int, input().split())
for i in range(r):
    List.append( [x for x in input().split()] )

for i in range(c):
    for kk in List:
        print(kk[i], end=" ")
    print()