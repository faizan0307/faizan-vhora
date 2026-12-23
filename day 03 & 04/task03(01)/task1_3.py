numbers = [11, 23, 30, 11, 40, 23, 50, 60, 30, 70, 80, 50, 90, 100, 11]

unique_numbers = []

# Remove duplicate values
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print(unique_numbers)
