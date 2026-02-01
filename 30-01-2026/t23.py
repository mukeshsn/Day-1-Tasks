a=int(input())
b=int(input())
c=int(input())
d=b*b-4*a*c
if d>0:
    print("Real and Distinct")
elif d==0:
    print("Real and Equal")
else:
    print("Imaginary")
