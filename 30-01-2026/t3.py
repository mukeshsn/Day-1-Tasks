p = float(input("Enter the value of p:"))
r = float(input("Enter the value of r:"))
t = int(input("Enter the value of t:"))
b = p * (1 + r/100) ** t - p
print(b)
