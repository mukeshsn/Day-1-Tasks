a=int(input())
b=0
if a==0:
    b=1
else:
    while a>0:
        b=b+1
        a=a//10
print(b)
