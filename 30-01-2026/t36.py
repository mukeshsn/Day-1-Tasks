a=int(input())
i=2
while i<=a:
    b=0
    j=1
    while j<=i:
        if i%j==0:
            b=b+1
        j=j+1
    if b==2:
        print(i,end=" ")
    i=i+1
