def modify_content(text):
    """
    Example modification function:
    Convert text to uppercase.
    You can change this to something else if you want.
    """
    return text.upper()

try:
    # Ask user for input file
    filename = input("Enter the filename to read: ")

    # Open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Modify content
    modified_content = modify_content(content)

    # Create new filename
    new_filename = "modified_" + filename

    # Write modified content to new file
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"File successfully modified and saved as '{new_filename}'")

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")

