a=int(input())
b=1
while a>0:
    b=b*(a%10)
    a=a//10
print(b)
