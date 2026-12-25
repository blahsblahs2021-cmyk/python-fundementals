todos = []

while True:
    choice = input("choose add/show/remove/stop: ").lower()
    if choice == 'stop':
        break
    elif choice == 'add':
        task = input('add in todo list: ')
        if len(task) != 0:
            todos.append(task)
    elif choice == 'show':
        for i, todo in enumerate(todos):
            print(f"{i+1} - {todo}")
    elif choice == 'remove':
        try:
            index = int(input('which task you wanna remove: '))
            todos.pop(todos[index-1])
        except(ValueError, IndexError):
            print('Invalid choice, try again')
    else: 
        print('Choose again')
            