# 5. Predict the number of days in a month
month = int(input("Enter the month number (1-12):"))
if(month > 12 or month <1):
    print("Enter valid month:")
else:
    if(month in [1,3,5,7,8,10,12]):
        print("31 Days")
    elif(month ==2):
        print("28 Days")
    else:
        print("30 days")
