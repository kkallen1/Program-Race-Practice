n = input().lower()

n = [x for x in n if x not in 'aoyeui']
print('.'+'.'.join(n))