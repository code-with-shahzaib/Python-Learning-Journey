# Input personal information from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))
university = input("Enter your university: ")
country = input("Enter your country: ")
favourite_language = input("Enter your favourite programming language: ")
career_goal = input("Enter your career goal: ")

# Output formatted personal profile
heading = "=" * 15 + " My Personal Profile " + "=" * 15
end_separator = "-" * 50

# Print the personal profile information entered by the user
print()
print(heading)
print()
print(f"My name is {name}.")
print(f"I am {age} years old.")
print(f"My approximate year of birth is {2026 - age}.")
print(f"I study at {university}.")
print(f"I live in {country}.")
print(f"My favourite programming language is {favourite_language}.")
print(f"My career goal is: {career_goal}.")

print(end_separator)
print("I'm building my future one line of code at a time!")
print()