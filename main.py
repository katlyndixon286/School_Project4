# Ask user for input
first_name = input("Enter your first name: Katlyn")
last_name = input("Enter your last name: Dixon")

# Combine full name
full_name = first_name + " Katlyn Dixon " + last_name

# Greeting
print(f"Hello, {full_name}!")

# Count letters (excluding spaces)
letter_count = len(full_name.replace(" ", ""))
print(f"Your full name has {letter_count} letters.")
