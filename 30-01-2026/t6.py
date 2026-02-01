a=input("Enter the shape:")
if a=="rectangle":
    b=int(input("Enter the length:"))
    c=int(input("Enter the breadth:"))
    d=b*c
    e=2*(b+c)
    print("Area:",d)
    print("Perimeter:",e)
if a=="circle":
    b=float(input("Enter the radius:"))
    c=2*3.14*b
    print(c)