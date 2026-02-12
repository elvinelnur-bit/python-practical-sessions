numbers = [1, 2, 2, 3, 3, 3]

counts = {}

for number in numbers:
    if number in counts:
        counts[number] += 1
    else:
        counts[number] = 1
print(counts)