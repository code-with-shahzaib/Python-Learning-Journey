# Requirements:
# 1. Ask the user to enter their age.
# 2. If age is below 13, print You are a Child.
# 3. If age is between 13 and 19, print You are a Teenager.
# 4. If age is between 20 and 59, print You are an Adult.
# 5. Otherwise, print You are a Senior Citizen.


age = int(input("Enter Your Age: "))

if (age <= 0): # To ensure Non Zero and Positive Age only.
    print("Please Enter a Valid Age.")

elif (age < 13):
    print("You are a Child.")

elif (age >= 13) and (age <= 19):
    print("You are a Teenager.")

elif (age >= 20) and (age <= 59):
    print("You are an Adult.")

else:
    print("You are a Senior Citizen.")