# Write a Python program that:
# 1. Starts with number = 1.
# 2. Uses a while loop.
# 3. Prints numbers from 1 to 10.
# 4. Prints only odd numbers.
# 5. Increases the number by 1 each iteration.


number = 1

while number <= 10:
    
    if number % 2 != 0:
        print(number)

    number += 1