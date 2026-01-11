s = int(input())
n = int(input())

k = sum(range(1, n + 1))

start_num = k + s - 1


for i in range(n, 0, -1):
    for j in range(i):
        print(start_num, end = " ")
        start_num = start_num - 1
    print()