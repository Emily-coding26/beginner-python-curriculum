# Problem 1
# Search the list and print whether "tiger" is found.
animals = ["cat", "dog", "tiger", "lion"]
print(animals)
for i in range(len(animals)):
    item = animals[i]
    if item == "tiger":
        print("tiger is found")
    

# Problem 2
# Count how many words have length greater than 5.
words = ["python", "cat", "elephant", "dog", "computer"]
count = 0
for j in range(len(words)):
    word_item = words[j]
    word_length = len(word_item)
    if word_length > 5:
        count = count + 1
print("Number of words have length greater than 5:", count)


# Problem 3
# Find and print the sum of all the numbers greater than 25 in the list.
numbers = [10, 32, 27, 8, 50]
sum = 0
for l in range(len(numbers)):
    num_item = numbers[l]
    if num_item > 25:
        sum = sum + num_item
print("sum of all the numbers greater than 25 in the list:", sum)



# Problem 4
# Find and print the biggest number in the list.
numbers = [12, 7, 33, 5]
biggest_num = 0
for t in range(len(numbers)):
    num_item = numbers[t]
    if num_item > biggest_num:
        biggest_num = num_item
print("biggest number in the list:", biggest_num)


# Problem 5
# Find and print the biggest number less than 100 in the list.
numbers = [104, 99, 86, 120, 101]
biggest_num = 0
for q in range(len(numbers)):
    num_item = numbers[q]
    if num_item < 100 and biggest_num < num_item:
        biggest_num = num_item
print("the biggest number less than 100 in the list:", biggest_num)