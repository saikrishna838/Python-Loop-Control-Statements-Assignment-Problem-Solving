n = int(input())

count1 = 0
count2 = 0

for i in range(1, n + 1):
    stars =  (n * 2) - i
    stars = stars - count1
    count1 = count1 + 1
    row = "  " * count2 + "* " * stars
    count2 = count2 + 2
    print(row)