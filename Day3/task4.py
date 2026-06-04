print("ATM Withdrawal system")
bal=float(input("enter balance:"))
amount=float(input("enter withdrawl amount:"))
if amount > bal:
    print("insufficient funds")
else:
    remaining_balance = bal-amount
    print("remaining balance:",remaining_balance)