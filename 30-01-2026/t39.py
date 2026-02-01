a=int(input())
b=0
i=1
while i<a:
    if a%i==0:
        b=b+i
    i=i+1
if b==a:
    print("Perfect")
else:
    print("Not Perfect")
