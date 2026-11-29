answer = input("What is answer to the Great Question of Life, the Universe, and Everything?").strip().lower()

match answer:
    case "42" | "forty-two" | "forty two" :
        print("yes")
    case _:
        print("no")
