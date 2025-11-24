#Welcome message

print("Welcome to my python program!")

#Create input

hours = input("How many hours did you workout today?")

#Convert Input to Float and added error messagge

try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

weekly_hours = hours * 7

#Display Output

print(f"You are on track to workout for {weekly_hours} hours this week.")

