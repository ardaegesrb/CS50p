list = {}
while True:
    try:
        item = input().strip().upper()

        if item in list:
            list[item] = list[item] + 1
        else:
            list[item] = 1

    except EOFError:
        print()
        break
for item in sorted(list):
    print(f"{list[item]} {item}")
