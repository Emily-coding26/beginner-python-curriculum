import random

# Problem 1
# Create a list of 3 operating systems.
# Print the last one using len().
# Then reverse the list and print it.
os_list = ["Windows", "ISO", "Android"]
print(os_list[len(os_list)-1])
os_list.reverse()
print("After reverse:", os_list)

# Problem 2
# Create a list of 4 school subjects.
# Print the second subject.
# Then sort them alphabetically and print the result.
ss_list = ["ELA", "Social Studies", "Math", "Science"]
print(ss_list[1])
ss_list.sort()
print("After sort:", ss_list)

# Problem 3 
# Create a list of 5 error codes.
# Print how many there are.
# Then use a for loop to print each error code.
ec_list = ["SyntaxError", "NameError", "TypeError", "ValueError" , "IndexError"]
print(len(ec_list))
for number in range (0, len(ec_list), 1):
    print(ec_list[number])

# Problem 4 
# Create a list of 2 programming languages.
# Print a random one.
# Then append another language and print the list.
pl_list = ["Java", "Python"]


# Problem 5
# Create a list of 6 passwords.
# Print the one in the middle using len().
# Then remove the first password in the list and print it.
