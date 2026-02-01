a=int(input())
b=a
c=0
while a>0:
    d=a%10
    e=1
    i=1
    while i<=d:
        e=e*i
        i=i+1
    c=c+e
    a=a//10
if b==c:
    print("Strong")
else:
    print("Not Strong")
