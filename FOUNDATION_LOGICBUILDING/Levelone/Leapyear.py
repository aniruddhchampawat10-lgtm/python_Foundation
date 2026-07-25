#5. LEAP YEAR IDENTIFICATION
year =int(input("Enter a number :"))
if(year%400 ==0):
    print("Leap Year")
elif(year%100==0 and year%400!=0):
    print("Not a Leap Year")
elif(year%4==0 and year%100!=0):
    print("Leap year")
else:
    print("Not a leap year")