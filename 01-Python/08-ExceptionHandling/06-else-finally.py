try:
    result = 10 / 2
except ZeroDivisionError:
    print("Error: Divided by zero!")
else:
    print(f"Success! Result is {result}")
finally:
    print("Execution complete.")
