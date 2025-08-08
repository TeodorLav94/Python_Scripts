input_str = input("Waiting for a list of numbers: ")

numbers = list(map(int, input_str.strip().split()))

unique_numbers = list(set(numbers))

number_tuple = tuple(unique_numbers)

min_val = min(number_tuple)
max_val = max(number_tuple)

print("Tuple without dulicates", number_tuple)
print("Minimum:", min_val)
print("Maximum:", max_val)
