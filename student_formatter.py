# Version 2: Clean and format student information using string methods

first_name = input("Enter first name: ").strip()
last_name = input("Enter last name: ").strip()
section = input("Enter section: ").strip()
favorite_subject = input("Enter favorite subject: ").strip()

# Combine and clean extra internal spaces if any
full_name = " ".join(f"{first_name} {last_name}".split())

# Apply required string formatting methods
formatted_name = full_name.title()
name_code = full_name.upper()
formatted_section = section.upper()
formatted_subject = " ".join(favorite_subject.split()).title()
char_count = len(formatted_name)

# Display formatted output
print("\nFormatted Output:")
print(f"Name: {formatted_name}")
print(f"Name Code: {name_code}")
print(f"Section: {formatted_section}")
print(f"Favorite Subject: {formatted_subject}")
print(f"Character Count: {char_count}")
