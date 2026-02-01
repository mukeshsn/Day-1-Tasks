a=int(input())
b=int(input())
if a+b>a*b:
    print("Sum is greater")
elif a*b>a+b:
    print("Product is greater")
else:
    print("Both are equal")
