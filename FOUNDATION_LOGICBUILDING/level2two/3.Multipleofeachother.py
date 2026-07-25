#3. Check if one number is a multiple of the other
num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))
if(num1==0 or num2==0):
    print("Can't check for multiples as one of the numbers is zero.") 
else:

    if(num1 % num2 == 0):
        print("The first number is a multiple of the second number.")
    elif(num2 % num1 == 0):
        print("The second number is a multiple of the first number.")
    else:
         print("Neither number is a multiple of the other.")