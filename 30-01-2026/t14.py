a=int(input("Enter the year:"))
if a%4==0 or a%400==0:
    print(a,"is leap year")
else:
    print(a,"is non leap year")
    