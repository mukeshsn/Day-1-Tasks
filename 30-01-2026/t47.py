a=int(input())
b=a
c=0
while a>0:
    c=c+(a%10)
    a=a//10
if b%c==0:
    print("Harshad")
else:
    print("Not Harshad")
