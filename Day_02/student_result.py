# Requirements:
# 1. Ask the student for their name.
# 2. Ask for marks in three subjects.
# 3. Calculate total marks.
# 4. Calculate percentage (assume each subject is out of 100).
# 5. Check whether the student passed or failed.
# 6. A student passes only if:
#    - Overall percentage is at least 50%.
#    - Marks in every subject are at least 40.
# 7. Display the student's name, total, percentage and result.

student_name = input("Enter Your Name: ")

eng_marks = float(input("Enter Your English Marks: "))
maths_marks = float(input("Enter Your MATHS Marks: "))
phy_marks = float(input("Enter Your Physics Marks: "))

total_marks = eng_marks + maths_marks + phy_marks

percentage = (total_marks / 300) * 100

print(f"Student's Name: {student_name}")
print(f"Your Total Marks are {total_marks} out of 300.")
print(f"You Got the {percentage:.2f}% in recent Exams.")
print(f"Is Pass: {(percentage >= 50 and eng_marks >= 40) and (maths_marks >= 40 and phy_marks >= 40)}") # Use this structure to check Result status because I don't have to use


