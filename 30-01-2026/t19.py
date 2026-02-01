balance=int(input())
amt=int(input())
if amt%100!=0:
    print("Withdrawal amount must be multiple of 100")
elif amt>balance:
    print("Insufficient balance")
elif balance-amt<500:
    print("Minimum balance should be 500")
else:
    print("Withdrawal successful")
