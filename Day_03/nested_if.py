# Requirements:
# 1. Ask the user for their age.
# 2. Ask whether they have passed the entrance test (yes or no).
# 3. If age is at least 18:
#    - Check whether they passed the entrance test.
#    - If yes, print Admission Approved.
#    - Otherwise, print Entrance Test Not Passed.
# 4. If age is below 18, print You are not eligible due to age requirements.
# Rules:
# - Use nested if statements.
# - Use input() and int().
# - Use .lower() for the entrance test response.
# - Write the code independently.


age = int(input("Enter Your Age: "))

if age >= 18:
    
    entrance_test_result = input("Is you have passed entrance test?(yes/no):  ").lower()
    if entrance_test_result == "yes":
        print("Admission Approved.")

    else:
        print("Entrance Test Not Passed.")

else:
    print("You are not eligible due to age requirements.")