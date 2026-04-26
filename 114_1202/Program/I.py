n = input()

ans = []
for i in range(1, len(n)):
    ans.append( abs(ord(n[i]) - ord(n[i-1])) )
print(*ans, sep="")