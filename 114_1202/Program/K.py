D = {1: ['A', 'M', 'W'], 3: ['J', 'V', 'X'], 6: ['S', 'F'], 0: ['B', 'N', 'Z'], 2: ['K', 'L', 'Y'], 5: ['T', 'G'], 9: ['C', 'P', 'I'], 4: ['U', 'H'], 8: ['D', 'O', 'Q'], 7: ['E', 'R']}

n = input()

kk = 8
ans = 0
for i in n:
    if kk>1:
        ans += int(i)*kk
        kk-=1
    else:
        ans += int(i)

ans %= 10
ans = 10 - ans
if ans == 10:
    ans = 0
ans = D[ans]
ans.sort()
print(*ans, sep="")