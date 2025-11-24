"""
Study Time Tracker

This program asks the user how many hours they studied today
and estimates how many hours they will study in a week if they
maintain the same pace.
"""

# Greets the user
print("Welcome to the Study Time Tracker!")

# Asks the user for today's study time
hours_input = input("How many hours did you study today? ")

try:
    # Trys to convert the user's input into a numeric value (float)
    hours = float(hours_input)
except ValueError:
    # Handles non-numeric input gracefully
    print("Please enter a valid number for hours studied.")
    exit()  # Exit early so the program does not crash

# Calculates estimated weekly study time
weekly_hours = hours * 7

# Displays the result in clear, friendly language
print(f"If you keep this up, you are on track to study about {weekly_hours:.1f} hours this week.")
