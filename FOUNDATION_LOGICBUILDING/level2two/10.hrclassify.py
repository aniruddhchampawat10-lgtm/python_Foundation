hr = int(input("Input an hour: "))
if hr < 0 or hr >= 24:
    print("Invalid time")
else:
    if hr >= 5 and hr < 12:
        print("Good Morning")
    elif hr >= 12 and hr < 17:
        print("Good Afternoon")
    elif hr >= 17 and hr <= 20:
        print("Good Evening")
    else:
        print("Good Night")