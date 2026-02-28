num1=int(input("enter first number :"))
num2=int(input("enter second number :"))
operator=input("enter operator :")

if operator=="+":
  print(num1+num2)

elif operator=="-":
  print(num1-num2)

elif operator=="*":
  print(num1*num2)

elif operator=="/":
  if num2==0:
    print("error: Cannot divide by zero")
  else:
    print(num1/num2)
else :
  print("invalid operator")