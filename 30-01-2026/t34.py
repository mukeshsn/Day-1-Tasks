a=int(input())
b=a
c=0
while a>0:
    d=a%10
    c=c+(d*d*d)
    a=a//10
if b==c:
    print("Armstrong")
else:
    print("Not Armstrong")
