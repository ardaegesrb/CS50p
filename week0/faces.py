
def convert(text):   
    return text.replace(":)", "🙂").replace(":(", "🙁")

def main():
    message = input()
    print(convert(message))

    main()
