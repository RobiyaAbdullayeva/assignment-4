stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}


def read_amount(text):
    text = text.strip()
    if not text.isdecimal():
        raise ValueError("amount must be a whole number")
    number = int(text)
    if number < 1 or number > 10:
        raise ValueError("amount must be from 1 to 10")
    return number


def sell(stock, title, amount):
    left = stock[title]  # KeyError if the title is missing
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[title] = left - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'title: amount'")
    title = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, title, amount)
    sale_record = (title, amount)
    return sale_record


sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        title, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown book {error}")
    else:
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for name, copies in sold.items():
        print(f"  {name}: {copies}")

    best_name = None
    best_copies = 0
    for name, copies in sold.items():
        if copies > best_copies:  # strict > keeps the first on ties
            best_name = name
            best_copies = copies
    print(f"Best seller: {best_name} ({best_copies} copies)")

empty = [name for name, copies in stock.items() if copies == 0]
if empty:
    print(f"Out of stock: {', '.join(empty)}")
else:
    print("Out of stock: none")
