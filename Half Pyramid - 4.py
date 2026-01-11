n = int(input())
k = int(input())

current_number = n + sum(range(1, k + 1)) - 1

for i in range(1, k + 1):
    for j in range(i):
        print(current_number, end=" ")
        current_number = current_number - 1
    print()