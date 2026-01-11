n = int(input())
sum_primes = 0

for i in range(n):
    num = int(input())
    is_prime = True
    if num <= 1:
        is_prime = False
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        sum_primes += num
print(sum_primes)
    