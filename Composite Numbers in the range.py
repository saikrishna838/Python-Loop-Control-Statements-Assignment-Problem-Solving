m = int(input())
n = int(input())

for num in range(m, n + 1):
    factor_count = 0
    for i in range(1, num + 1):
        if num % i == 0:
            factor_count = factor_count + 1
    if factor_count > 2:
        print(num)
            