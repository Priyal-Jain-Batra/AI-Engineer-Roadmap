try:
    with open("missing_file.txt", "r") as file:
        content = file.read()
except FileNotFoundError as error:
    print(f"System Message: {error}")
