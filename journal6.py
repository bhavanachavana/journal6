import sys

# If user provides argument through sys.argv
if len(sys.argv) > 1:
    input_str = sys.argv[1]
    print("User provided input through command-line arguments.")
else:
    # Ask user input if no argument is provided
    input_str = input("Enter a string: ")
    print("User entered input manually.")

# Normalize string: remove spaces and convert to lowercase
clean_str = input_str.replace(" ", "").lower()

# Check palindrome
if clean_str == clean_str[::-1]:
    print(f"'{input_str}' is a palindrome.")
else:
    print(f"'{input_str}' is not a palindrome.")
