u=int(input())
if u<=100:
    bill=u*1
elif u<=200:
    bill=100*1+(u-100)*2
else:
    bill=100*1+100*2+(u-200)*3
print(bill)
