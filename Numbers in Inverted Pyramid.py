n = int(input())


for i in range(n):
    spaces = " " * (i)
    print(spaces, end="")
    for j in range(1, (n + 1) - i):
        print(str(j), end= " ")
    print()
        