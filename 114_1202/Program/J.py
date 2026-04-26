n = list(map(int, input().split('.')))

n = [bin(x)[2::] for x in n]
ans = []
for x in n:
    ans.append( '0'*(8-len(x)) + x )

print(*ans,sep="")