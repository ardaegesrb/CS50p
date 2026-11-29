numbers = ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0")
punc = (
    "!",
    ",",
    ".",
    "?",
    ":",
    "+",
    "<",
    ">",
    "&",
    "'",
    '"',
    ";",
    "/",
    "{",
    "}",
    "%",
    "^",
    "[",
    "]",
    "£",
    "#",
    "½",
    "*",
    "=",
    "-",
    "_",
)


def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False

    if s[0] in numbers or s[1] in numbers:
        return False

    for char in s:
        if char in punc or char == " ":
            return False

    for char in s:
        if char in numbers:
            if char == "0":
                return False
            for rest in s[s.index(char) :]:
                if rest not in numbers:
                    return False
            break

    return True


main()
