def check_even_odd(num):
    if num%2==0:
      return"even"
    else:
       return "odd"
number=int(input("enter the number:"))
result=check_even_odd(number)
print("result:",result)