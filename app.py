print("Welcome to my Python program!")

# Ask the user for input
hours_input = input("How many hours did you study today? ")

try:
    # Try to convert the input into a number
   hours = float(hours_input)
except ValueError:
    # If the user types something invalid, like "two"
    print("Please enter a valid number for hours studied.")
    exit()

# Calculate weekly hours
weekly_hours = hours * 7

# Display the result
print(f"If you keep this up, you are on track to study about {weekly_hours:.1f} hours this week.")
5