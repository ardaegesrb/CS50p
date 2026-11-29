def main ():
    time = input("What time is it?")
    total = convert(time)

    if 420 <= total <= 480:
        print("breakfast time")

    elif 720 <= total <= 780:
        print("lunch time")

    elif 1080 <= total <= 1140:
        print("dinner time")

def convert(time):
   hours, minutes = time.split(":")
   total = int(hours) * 60 + int(minutes)
   return total

if __name__ == "__main__":
    main()
