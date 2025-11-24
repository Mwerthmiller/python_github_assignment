print("Welcome to my python program!")

hours = input("How many hours did you workout today?")

#Convert Input to Float

hours=float(hours)
weekly_hours = hours * 7

#Display Output

print(f"You are on track to workout for {weekly_hours} hours this week.")

#Error Message

try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()