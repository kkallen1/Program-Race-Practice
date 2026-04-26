n = int(input())
for _ in range(n):
    L = [x for x in input().split()]
    
    Sum = 0
    for i in range(0, 20, 2):
        Sum += int( (L[i]+L[i+1]), 16)

    # 若超過16位（2^16 = 65535）  =>  進位的再加回來
    if Sum > 0xffff:
        Sum = Sum + Sum//0x10000
    
    # 轉為1的補數並轉回 十六進制
    print(hex(Sum^0xffff)[-4:])