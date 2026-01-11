n = int(input())

count = 0
 
for i in range(1, n + 1):
    spaces = " " * (n - i)
    print(spaces, end="")
    for j in range(1, i + 1):
        print(str(j), end= " ")
    print()
    
for i in range(1, n):
    spaces = " " * i
    print(spaces, end= "")
    for j in range(1, (n + 1) - i):
        print(str(j - count), end= " ")
    print()
 