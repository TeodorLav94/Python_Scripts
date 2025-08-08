input_str = input("Waiting for a string: ")

char_count = {}

for c in input_str:
    char_count[c] = char_count.get(c, 0) + 1

for char, count in char_count.items():
    print(f"{char}: {count}")