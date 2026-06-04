def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "cannot divide by zero"
    return a/b
num1=float(input("enter the number1:"))
num2=float(input("enter the number2:"))
print("choose operations:")
print("1.addition:")
print("2.subraction")
print("3.multiplication")
print("4.division")
choice= input("enter the choice(1/2/3/4):")
if choice == '1':
    print("Result:",add(num1,num2))
elif choice=='2':
    print("Result:",sub(num1,num2))
elif choice=='3':
    print("Result:",mul(num1,num2))
elif choice=='4':
    print("Result:",div(num1,num2))
else:
    print("invalid choice")
