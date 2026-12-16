# Write a program using a for loop and range() that:
# 1. Prints numbers from 1 to 20.
# 2. Prints only even numbers.
# 3. Uses an if statement to check whether a number is even.

for num in range(1, 21):
    if num % 2 == 0:
        print(num)