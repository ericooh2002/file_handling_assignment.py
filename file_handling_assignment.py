# File Handling and Exception Handling Assignment
# Author: Eric Kimeu
# Description:
# 1. Reads a file and writes a modified version to a new file.
# 2. Handles errors if the file does not exist or cannot be read.

def modify_content(content):
    """
    Modifies the file content. 
    For this example, we'll convert all text to uppercase.
    """
    return content.upper()


def read_and_write_file():
    """
    Reads a file specified by the user and writes a modified version to a new file.
    Handles exceptions if the file doesn't exist or cannot be read.
    """
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as file:
            content = file.read()

        # Modify content
        modified_content = modify_content(content)

        # Save to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"File has been successfully modified and saved as '{new_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"Error: You do not have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Run the function
if __name__ == "__main__":
    read_and_write_file()
