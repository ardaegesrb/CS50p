while True:
    try:
        x, y = input("Fraction: ").strip().split("/")
        x = int(x)
        y = int(y)
        if x < 0 or y < 0 or x>y:
            continue
        if y != 0 or x < y :
            break

    except(ValueError, ZeroDivisionError):
        pass

yuzde = round((x / y) * 100)
if yuzde >= 99:
    print("F")
elif yuzde <=1 :
    print("E")
else:
    print(f"{yuzde}%")
