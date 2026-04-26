from decimal import Decimal,ROUND_HALF_UP

for _ in range(int(input())):
    n = input()

    n = Decimal(n)
    n = n.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    if n == -0.00:
        print(f"{0:0.2f}")
    else:
        print(f"{n:0.2f}")