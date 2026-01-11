m = int(input())
n = int(input())

found = False


for num in range(m, n + 1):
    digits = str(num)
    power = len(digits)
    sum_of_powers = 0
    for digit in digits:
        sum_of_powers = sum_of_powers + (int(digit) ** power)
    if sum_of_powers == num:
        print(num, end= " ")
        found = True
        
if not found:
    print(-1)