import json

todoList = []

# Checks if task_list.json exists and loads task list
# If list does not exist task_list.json will be created
try:
    with open('task_list.json', 'r') as file:
        d = json.load(file)
        todoList.extend(d)
except FileNotFoundError:
    pass

def view_list():
        if not todoList:
            print("Task list is empty")
            return
        print("List of tasks:")
        for i, v in enumerate(todoList):
            print(f"  {i + 1}: {v}")

def save_task(task_list):
    with open('task_list.json', 'w') as file:
        json.dump(task_list, file)

def remove_task(task_idx):
    todoList.pop(task_idx)

def add_task(task):
    todoList.append(task)

print('Enter "commands" to view the list of commands')

while True:
    user_input = input("Enter a command: ")
    if user_input == "commands":
        print(
            "List of commands:\n"
            "  quit: Quit To-Do list program\n"
            "  view: View list of tasks\n"
            "  add: Add a task to the list\n"
            "  remove: Remove a task from the list"
        )
    
    elif user_input == "quit":
        break
    
    elif user_input == "view":
        view_list()

    elif user_input == "add":
        task = input("Enter a task to add: ")
        add_task(task)
        save_task(todoList)
        print(f'Added "{task}" to the list')    
    
    elif user_input == "remove":
        try:
            if not todoList:
                print("Task list is empty")
                continue
            view_list()
            idx = int(input("Enter the task number to remove: ")) - 1
            if idx < 0:
                print("Error: Invalid task number")
                continue
            task = todoList[idx]
            remove_task(idx)
            save_task(todoList)
            print(f'Removed "{task}" from the list')
        except (IndexError, ValueError):
            print("Error: Invalid task number")
    
    else:
        print("Error: Invalid command")