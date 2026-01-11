n = int(input())

count = 0


for i in range(1, n + 1):
    divisible = False
  
    for j in range(2, 11):
        if i % j == 0:
            divisible = True
            break
        
    if not divisible:
        count = count + 1
           
        
           
print(count)