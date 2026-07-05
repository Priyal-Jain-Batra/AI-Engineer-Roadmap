
def write_to_file():
    try:
        with open("notes.txt", "w", encoding="utf-8") as file:
         note = input("Enter Note: ")
         file.write(f"\n {note}")
         print("✓ Note saved successfully.")
    except Exception as e:
        print(f"An error occurred while writing: {e}")

def append_to_file():
    try:
        with open("notes.txt", "a", encoding="utf-8") as file:
         note = input("Enter Note: ")
         file.write(f"\n {note}")
         print("✓ Note saved successfully.")
    except Exception as e:
        print(f"An error occurred while writing: {e}")

def read_from_file():
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            content = file.read()
            print(content)
    except FileNotFoundError as e:
        print("Error:", "notes.txt file not found. Please create the file first.")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")


def main():
    while True:
        print("\n\n========== Notes ==========")
        print(" 1. Overwrite Notes")
        print(" 2. Append Notes")
        print(" 3. Read Notes")
        print(" 4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            write_to_file()
        elif choice == "2":
            append_to_file()
        elif choice == "3":
            read_from_file()
        elif choice == "4":
            print("\n Thank you!")
            break
        else:
            print("\n Invalid choice. Please try again.")
            
main()