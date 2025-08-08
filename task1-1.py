import sys
import os

def get_file_extension(filename):
    name, extension = os.path.splitext(filename)
    if not extension:
        raise ValueError("File has no extension")
    return extension        

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 task1-1.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    try:
        extension = get_file_extension(filename)
        print(f"The file extension is: {extension}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(2)