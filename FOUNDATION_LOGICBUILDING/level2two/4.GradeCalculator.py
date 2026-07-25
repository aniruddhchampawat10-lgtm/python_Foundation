#4. Grade Calculator
marks = int(input("Enter yourmarks:"))
if(marks>100 or marks<0):
    print("Please enter valid marks")
else:
    if(marks>=90):
        print("Grade A")
    elif(marks>=80):
        print("Grade B")
    elif(marks>=70):
        print("Grade C")
    elif(marks>=60):
        print("Grade D")
    else:
        print("Grade F")