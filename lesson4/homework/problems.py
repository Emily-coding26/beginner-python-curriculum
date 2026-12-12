import random

# Problem 1
# Create a list of 3 operating systems.
# Print the last one using len().
# Then reverse the list and print it.
os_list = ["Windows", "ISO", "Android"]
print(os_list[-1])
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
length = len(pl_list)
random_index = random.randint(0,length-1)
random_lang = pl_list[random_index]
print(random_lang)
pl_list.append("JavaScript")
print("Java script:",pl_list)

# Problem 5
# Create a list of 6 passwords.
# Print the one in the middle using len().
# Then remove the first password in the list and print it.
pa_list = ["1234", "2345", "3456", "4567", "5678", "6789"]
middle_index = len(pa_list) // 2
print("Password at middle index:", pa_list[middle_index])
pa_list.remove(pa_list[0])
print("After remove the first password:", pa_list)




