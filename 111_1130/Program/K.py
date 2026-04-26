def f(n):
    ans = []

    if n%2 == 0:
        ans.append(2)
        while n%2 == 0:
            n//=2

    for i in range(3, n+1, 2):
        if n%i == 0:
            ans.append(i)
            while n%i == 0:
                n//=i
    
    return len(ans)
        

n = int(input())
while n != 0:
    print(f"{n} : {f(n)}")

    n = int(input())