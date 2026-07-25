side1 = int(input("Enter the length of side1 in cm"))
side2 = int(input("Enter the length of side2 in cm"))
side3 = int(input("Enter the length of side3 in cm"))
if(side1 < side2+side3 and side2 < side1+side3 and side3 < side1 + side2 ):
    print("valid triangle")
else:
    print("invalid triangle")


