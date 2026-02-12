numbers = [10, 45, 3, 99, 23]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("En boyuk eded: ", largest)
