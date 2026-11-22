# Homework Problem 1
# Ask the user for two numbers.
# Print their quotient and remainder on separate lines.
number1 = input("what is the first number?")
number2 = input("what is the second number?")
print("the quotient is", int(number1)// int(number2))
print("the remainder is", int(number1) % int(number2))

# Homework Problem 2
# Ask the user for their favorite animal and favorite color.
# Print a sentence combining them like: "A blue tiger would be awesome!"
fav_animal = input("what is your favorite animal?")
fav_color = input("what is your favorite color?")
print("A",fav_color, fav_animal, "would be cool!")



# Homework Problem 3
# Use a for loop to print all the even numbers from 0 to 10 (including 10).
print("The even numbers from 0 to 10 are")
for number in range(0, 11, 2):
    print(number)

# Homework Problem 4
# Ask the user how many push-ups they can do.
# Multiply it by 7 and print how many they could do in a week.
push_up = input("how many push-ups can you do?")
print("You could do",int(push_up)*7,"push-ups in a week.")


# Homework Problem 5
# Use a for loop to print the square of each number from 1 to 6.
# (Example: 1*1=1, 2*2=4, etc.)
print("The squares of numbers from 1 to 6 are:")
for square_num in range(1,7,1):
    print(square_num ** 2)