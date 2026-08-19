while True:
  try:
    emp_id = int(input("Enter Employee ID: "))
    break  # Exit loop if input is a valid number
  except ValueError:
    print("❌ Invalid Employee ID.")
    print("Please enter a number.\n")

print(f"Success! Your Employee ID is {emp_id}")
