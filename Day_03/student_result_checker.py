# Requirements:

#     1. Student name and three subject marks.
#     2. Calculate total marks and percentage.
#     3. If any subject has marks below 40, the student fails.
#     4. Otherwise, if percentage is at least 50, the student passes.
#     5. Otherwise, the student fails.
#     6. Display PASS or FAIL instead of True or False.


student_name = input("Enter Your Name: ").strip()

eng_marks = float(input("Enter Your English Marks: "))
maths_marks = float(input("Enter Your MATHS Marks: "))
phy_marks = float(input("Enter Your Physics Marks: "))

total_marks = eng_marks + maths_marks + phy_marks

percentage = (total_marks / 300) * 100


if (eng_marks >= 40 and maths_marks >= 40) and (phy_marks >= 40 and percentage >= 50):
    result = "Passed"

else:
    result = "Failed"

print(f"Student's Name: {student_name}")
print(f"You have Got {total_marks} out of 300.")
print(f"You Got {percentage:.2f}%.")
print(f"You Have {result}")
