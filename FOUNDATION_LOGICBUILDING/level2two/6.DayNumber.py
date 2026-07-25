#6. Predict the day of the week for a given date
day = int(input("Enter the day (1-31):"))
month = int(input("Enter the month (1-12):"))
year = int(input("Enter the year:"))

# Simple implementation - does not account for leap years or different calendar systems
if month == 1:
    month = 13
    year -= 1
elif month == 2:
    month = 14
    year -= 1

k = day
j = year // 100
q = year % 100

h = (k + (13 * (month + 1)) // 5 + q + q // 4 + j // 4 - 2 * j) % 7

# Convert the result to a day name
days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
print(f"The day of the week for {day}/{month}/{year} is {days[h]}")
#EXPLANATION:
# This code uses Zeller's Congruence algorithm to calculate the day of the week for a given date. It takes into account the day, month, and year, and adjusts the month and year for January and February. The result is then mapped to the corresponding day of the week.  Note that this implementation does not account for leap years or different calendar systems, so it may not be accurate for all dates.