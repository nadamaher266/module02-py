number1=float(input("Enter the first number:"))
number2=float(input("Enter the second number:"))

x=number1*number2
print(number1,"x",number2,"=",x)
if x>0:
   print("The result is positive.")
elif x<0:
   print("The result is negative.")
else:
   print("The result is positive and negative.")
