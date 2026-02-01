a=int(input())
b=-1
c=-1
while a>0:
    d=a%10
    if d>b:
        c=b
        b=d
    elif d!=b and d>c:
        c=d
    a=a//10
print(c)
