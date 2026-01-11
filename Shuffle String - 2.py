s1 = input()
s2 = input()

length1 = len(s1)
length2 = len(s2)

result = ""

for i in range(min(length1, length2)):
    if i % 2 == 0:
        result = result + s1[i]
    else:
        result = result + s2[i]
        
print(result)
