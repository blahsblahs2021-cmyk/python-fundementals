import json



def load_expenses():
    with open('expenses.json', 'r') as f:
        data = json.load(f)
    return data
try:
    expenses = load_expenses()
except FileNotFoundError:
    expenses = []
    
def save_expenses(expenses):
    with open('expenses.json', 'w') as f:
        json.dump(expenses,f)
        
        #for expense in expenses:
            #f.write(f"Name: {expense['name']} => Amount: {expense['amount']}\n")
        #f.write(f"Total: {total}")

while True:
    try:
        choice = input("You can choose (Add/Show/Remove/Stop/Save/Total): ").lower().strip()
        if choice == 'stop':
            break
        if choice == 'add':
            name = input("Enter the item's name: ")
            amount = int(input("Enter the amount: "))
            expenses.append({'name': name, 'amount': amount})
            
        if choice == 'show':
            print("--Your expenses----")
            for expense in expenses:
                print(f"Name: {expense['name']} => Amount: {expense['amount']}")
        
        if choice == 'remove':
            print("--Your expenses----")
            for i,expense in enumerate(expenses):
                print(f"{i+1} - Name: {expense['name']} => Amount: {expense['amount']}")
            index = int(input("Choose what you gonna remove: "))
            if 1 <= index <= len(expenses):
                expenses.pop(index-1)
            else:
                print('Invalid number')
        if choice == 'total':
            total = sum(expense['amount'] for expense in expenses) 
            print(f"Total: {total}")
        if choice == 'save':
            if len(expenses) > 0:
                total = sum(expense['amount'] for expense in expenses)
                save_expenses(expenses)
    except ValueError:
            print("Invalid input, check again!")

