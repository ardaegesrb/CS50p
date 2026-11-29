price = 50

while price > 0:
    print("Amount Due:", price)
    coin = int(input("Insert Coin: "))
    if coin in [25, 10, 5]:
        price = price - coin

if price <= 0 :
    print("Change Owed:", price * -1)
