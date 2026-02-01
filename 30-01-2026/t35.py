a=int(input())
b=0
i=1
while i<=a:
    if a%i==0:
        b=b+1
    i=i+1
if b==2:
    print("Prime")
else:
    print("Not Prime")
