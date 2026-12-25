candies = [
    {'name': 'Peach', 'price': 5},
    {'name': 'Mint', 'price': 3},
    {'name': 'Caramel', 'price': 7},
    {'name': 'Orange', 'price': 4},
]
total = 0

def show_menu():
    print("/---CANDIES--/")
    for i, candy in enumerate((candies)):
        print(f"{i+1} - {candy['name']} | {candy['price']} dinars")


def save_receipt(total):
    with open('receipt.txt', 'w') as f:
        f.write(f"Thank you Ahmed!\n")
        f.write(f"Total paid: {total} dinars\n")
        f.write(f"Come again!\n")
    print("Receipt saved to receipt.txt")

    
while True:
    show_menu()
    choice = input("Chooose a number or type 'stop': ")
    if choice == 'stop':
        break
    try:
        index = int(choice) - 1
        candy = candies[index]
        total += candy['price']
        print(f"You added {candy['name']}. Total: {total}")
    except (ValueError, IndexError):
        print("Invalid choice, try again!")

print(f"Final total: {total} dinars")
save_receipt(total)

        



