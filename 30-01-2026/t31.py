a=int(input())
b=0
c=0
while a>0:
    d=a%10
    if d%2==0:
        b=b+1
    else:
        c=c+1
    a=a//10
print(b,c)
