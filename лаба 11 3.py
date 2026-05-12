import csv
total = 0
print("Нужно купить:\n")
with open("products.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["Продукт"]
        quantity = int(row["Количество"])
        price = int(row["Цена"])
        total += quantity * price
        print(f"{product} - {quantity} шт. за {price} руб.")
print(f"\nИтоговая сумма: {total} руб.")