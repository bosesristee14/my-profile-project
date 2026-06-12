# -------------------------------------------------
# This program asks the user for their name, age, and hobby,
# then prints a warm, customized greeting

print("Welcome to the portfolio creator! \ n")

#  Asking questions and using variables to store answers
user_name = input("What is your name?")
user_age = input("Awesome, what is your age?")
user_hobby = input("what is your absolute favorite hobby or pastime?")

# Formatting separator for a clean look
print("\n" + "-"*40 + "\n")

#  Using f-strings to display a personalized, friendly message
welcome_message = (
    f" Welcome {user_name}! It is incredibly wonderful to meet you. \n"
    f"Wow, {user_age} is a fantastic age! \n"
       f"It sounds like {user_hobby} is an amazing way to spend your time. Keep doing what you love!"
)

# Displaying the final result
print(welcome_message)
print("\n" + "-"*40)
print("Thank you for sharing")
