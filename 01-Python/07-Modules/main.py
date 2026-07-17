import greetings

print(greetings.__file__)

print("\n========== FILE CONTENT ==========\n")

with open(greetings.__file__, "r", encoding="utf-8") as f:
    print(f.read())

print("\n========== MODULE CONTENT ==========\n")
print(dir(greetings))