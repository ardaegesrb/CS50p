greeting = input("What is your greeting?").strip().lower()


if greeting.find("hello") !=-1:
    print("$0")

elif greeting.find("h") == 0 and greeting != "h":
    print("$20")

else:
    print("$100")

