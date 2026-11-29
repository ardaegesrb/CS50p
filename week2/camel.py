camel = input("camelCase: ").strip()
result=""

for c in camel:

    if c.isupper():
        result = result + "_" + c.lower()
    else:
        result = result + c

print("snake_case:", result)
