a=int(input("Enter the number:"))
print("divisible"*(a%5==0 and a%11==0)+"non divisible"*(a%5!=0 and a%11!=0))