#7 Largest of three numbers
num1 = int(input("Enter the first number :"))
num2 = int(input("Enter the second number:"))
num3 = int(input("Enter the Third Number :"))
if(num1==num2==num3):
    print("All three numbers are equal.")
elif(num1>=num2 and num1>=num3):
    print(num1,"is the largest number.")
elif(num2>=num3 and num2>=num1):
    print(num2,"is the largest number.")
else:
    print(num3,"is the largest number.")

