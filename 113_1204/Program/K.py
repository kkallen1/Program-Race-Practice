# 這是俊欽老師提供的 code
from decimal import Decimal,ROUND_HALF_UP

n=int(input())
m=[]
for i in range(n):
    a=(input())
    m.append(a)
for i in range(n):
    t=Decimal((m[i])) #取精度高的表示法
    k=t.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
    if k==-0.00:
        print(f'{0:0.2f}')
    else:
        print(f'{k:0.2f}')