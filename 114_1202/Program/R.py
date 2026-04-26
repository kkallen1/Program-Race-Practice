# TLE

import heapq

m, n = map(int, input().split())

mz = [list(map(int, input().split())) for _ in range(m)]
dp = [[float('inf')]*n for _ in range(m)]
dp[0][0] = mz[0][0]

# cost, x, y
heap = [(mz[0][0], 0, 0)]

while heap:
    cost, x, y = heapq.heappop(heap)

    if x == m-1 and y == n-1:
        print(cost)
        break

    if dp[x][y] < cost:
        continue

    if 0<=y+1<n:
        heapq.heappush(heap, (cost+mz[x][y+1], x, y+1))
    if 0<=x+1<m:
        heapq.heappush(heap, (cost+mz[x+1][y], x+1, y))