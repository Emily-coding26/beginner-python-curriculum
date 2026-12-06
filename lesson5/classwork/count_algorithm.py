animals = ["cat", "tiger", "dog", "cat", "cat", "flamingo"]
print(animals)

count = 0
for i in range(len(animals)): # Go through each item in the list
    item = animals[1]
    if item =="cat": # checking if item is "cat"", if it is, add 1 to counter
        count == count + 1

print(count)