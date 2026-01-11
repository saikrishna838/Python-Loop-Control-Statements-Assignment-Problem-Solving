m = int(input())
n = int(input())

for i in range(1, m + 1):
    if i % 2 != 0:
        plus = "+ " * n
        print(plus)
    else:
        hypen = "- " * n
        print(hypen)