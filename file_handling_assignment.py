# file_handling_assignment.py

def file_read_write():
    try:
        # Read from input.txt
        with open("input.txt", "r") as infile:
            content = infile.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Write to output.txt
        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("File has been read and modified content saved to output.txt")

    except FileNotFoundError:
        print("Error: input.txt not found. Please create the file and add some text.")


def error_handling_lab():
    filename = input("Enter the filename you want to read: ")

    try:
        with open(filename, "r") as file:
            print("\n--- File Content ---")
            print(file.read())

    except FileNotFoundError:
        print("Error: File does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    print("1. File Read & Write Challenge")
    file_read_write()

    print("\n2. Error Handling Lab")
    error_handling_lab()
