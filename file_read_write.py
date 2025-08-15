# file_read_write.py

# Ask user for filename
filename = input("Enter the filename to read: ")

try:
    # Try to open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Process content - Example: uppercase
    modified_content = content.upper()

    # Write processed content to a new file
    with open("output.txt", "w") as file:
        file.write(modified_content)

    print("✅ File processed successfully! Modified version saved as 'output.txt'")

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' was not found.")
except PermissionError:
    print(f"❌ Error: You don't have permission to read '{filename}'.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
