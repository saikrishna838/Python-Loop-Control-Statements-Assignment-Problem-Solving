import math

n = int(input())

count = 0

for a in range(1, n + 1):
    for b in range(a + 1, n + 1):
        c = math.isqrt(a ** 2 + b ** 2)
        if c <= n and a ** 2 + b ** 2 == c ** 2:
            count = count + 1
                
print(count)
                    
                
    