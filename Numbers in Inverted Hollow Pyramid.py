start_num_S=int(input())
num_row_N=int(input())
string=start_num_S
for i in range(1,num_row_N+1):
    row=""
    for j in range(i,num_row_N+1):
        if i==1 or i==num_row_N-1 or i==num_row_N:
            row+=str(string)+" "
            string+=1
        else:
            if j==i or j==num_row_N:
                row+=str(string)+" "
                string+=1
            else:
                row+="  "
                string+=1
    print((" "*(i-1))+row)