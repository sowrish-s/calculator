#   CALCULATOR

num1=float(input("Enter first number : "))
num2=float(input("Enter second number : "))
print("1. Addition ; 2. Subtraction ; 3. Multiplication ; 4. Division")
choice=int(input("Enter your choice : "))
if choice==1:
    print(f"{num1+num2:g}")
elif choice==2:
    print(f"{num1-num2:g}")
elif choice==3:
    print(f"{num1*num2:g}")
elif choice==4:
    if num2==0:
        print("Please enter any other number than zero!")
    else:
        print(f"{num1/num2:g}")
else:
    print("Please enter a valid number from 1-4!") 
