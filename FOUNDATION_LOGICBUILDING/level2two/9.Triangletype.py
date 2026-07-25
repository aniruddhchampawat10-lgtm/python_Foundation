side1 = int(input("Enter the length of side 1 in cm : "))
side2 = int(input("Enter the length of side 2 in cm : "))
side3 = int(input("Enter the length of side 3 in cm : "))
if side1 < side2 + side3 and side2 < side1 + side3 and side3 < side1 + side2:
    # classify triangle

    if(side1==side2==side3):
        print("Equilaterial triangle")
    elif(side1==side2 or side2==side3 or side1==side3):
        print("Issoceles triangle")
    else:
        print("Scalene triangle")
else:
    print("Invalid triangle")