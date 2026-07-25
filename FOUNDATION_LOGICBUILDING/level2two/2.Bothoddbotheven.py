#2. Check if both numbers are both odd and even
num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))
if(num1 % 2 == 0 and num2 % 2 == 0):
    print("Both numbers are even.")
elif(num1 % 2 == 1 and num2 % 2 == 1):
    print("Both numbers are odd.")
else:
    print("The numbers are neither both odd nor both even.")