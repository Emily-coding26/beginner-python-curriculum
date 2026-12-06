import random

#skip problems 3 and 5 

# Problem 1
# Create a list of 4 car brands.
# Print the first and last.
# Then add another brand using append() and print the updated list.
car_brands = ["Toyota", "Honda", "Ford", "Chevrolet"]
print(car_brands[0])
print(car_brands[len(-1)])
car_brands.append("Hyundai")
print("Updated list:", car_brands)

# Problem 2
# Create a list of 5 numbers.
# Print the number at index 2.
# Then insert a new number at index 2 and print the updated list.
list_of_numbers = [10, 20, 30, 40, 50]
print("Number at index 2:", list_of_numbers[2])
list_of_numbers.insert(2)
print("Updated list:", list_of_numbers) 


# Problem 3
# Create a list of 3 cities.
# Print the length of the list.
# Then use a for loop to print each city.



# Problem 4
# Create a list of 6 file extensions.
# Print a random one.
# Then pop one at index 3 and print the updated list.
list_of_extensions = [".txt", ".jpg", ".png", ".pdf", ".docx", ".xlsx"]
random_index = random.randint(0, len(list_of_extensions) - 1)
print("Random extension:", list_of_extensions[random_index])
list_of_extensions.pop(3)
print("Updated list after popping index 3:", list_of_extensions)


# Problem 5
# Create a list of 8 names.
# Print the one at the middle index using len().
# Then use a for loop to print all the names.
