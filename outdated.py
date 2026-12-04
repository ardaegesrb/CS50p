months = {
    "January" : "01",
    "February" : "02",
    "March" : "03",
    "April" : "04",
    "May" : "05",
    "June" : "06",
    "July" : "07",
    "August" : "08",
    "September" : "09",
    "October" : "10",
    "November" : "11",
    "December" : "12"}

while True:
    date = input("Date: ").strip()
    try:
        if "/" in date:
            month, day, year = date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)
            if month in months:
                month = months[month]
                break

        elif "," in date:
            month_str, day_str, year = date.split(" ")
            if not day_str.endswith(","):
                continue
            day = int(day_str.replace(",",""))
            year = int(year)
            if month_str in months:
                month = months[month_str]
            else:
                continue
        else:
            continue

        if 1 <= day <= 31 and 1 <= int(month) <= 12:
            break
    except ValueError:
        pass

print(f"{year}-{month:02}-{day:02}")
