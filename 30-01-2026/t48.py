a=int(input())
b=0
while a>0:
    c=a%10
    if c==2 or c==3 or c==5 or c==7:
        b=b+c
    a=a//10
print(b)
