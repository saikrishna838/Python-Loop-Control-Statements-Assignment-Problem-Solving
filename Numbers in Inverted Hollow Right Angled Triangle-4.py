s=int(input())
num_N=int(input())
num=s
for i in range(1,num_N+1):
    num +=i
for j in range(1,num_N+1):
    row=""
    for k in range(j,num_N+1):
        if j==1 or j==num_N-1 or j==num_N:
            row+=str(num-1)+" "
            num-=1
        else:
            if k==j or k==num_N:
                row+=str(num-1)+" "
                num-=1
            else:
                row+="  "
                num-=1
    print(("  ")*(j-1)+row)
            