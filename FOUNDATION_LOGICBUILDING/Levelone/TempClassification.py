#7) Temperature Classification
temp = int(input("Enter temperature in Celsius: "))

if temp < 0:
    print("Extreme Cold")
elif temp < 20:
    print("Cold")
elif temp < 30:
    print("Warm")
elif temp < 40:
    print("Hot")
else:
    print("Extreme Hot")