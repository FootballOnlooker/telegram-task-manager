import json

TASKS_FILE = 'tasks.json'


def show_menu():
    print('=== TASK MANAGER ===\n1. Add task\n2. Show tasks\n3. Complete task\n4. Delete task\n5. Exit\n')


def add_task(tasks):
    task = input('Enter task title: ').strip()
    if not task:
        print('Task title cannot be empty.\n')
        return False
    tasks.append({'title': task,
                  'done': False})
    print('Task successfully added!\n')
    return True


def show_tasks(tasks):
    if not tasks:
        print('No tasks found.\n')
        return
    for index, task in enumerate(tasks, start=1):
        status = '[x]' if task["done"] else '[ ]'
        print(f'{index}. {status} {task["title"]}')
    print('\n')


def get_task_index(tasks):
    if not tasks:
        print('No tasks found.\n')
        return
    show_tasks(tasks)
    try:
        number = int(input('Enter task index: '))
        if number <= 0 or number > len(tasks):
            print('Invalid task index.\n')
            return
    except ValueError:
        print('Invalid task number.\n')
        return
    return number - 1


def complete_task(tasks):
    index = get_task_index(tasks)
    if index is None:
        return False
    if tasks[index]['done']:
        print('Task is already completed!\n')
        return False
    tasks[index]['done'] = True
    print('Task successfully completed!\n')
    return True


def delete_task(tasks):
    index = get_task_index(tasks)
    if index is None:
        return False
    tasks.pop(index)
    print('Task successfully deleted!\n')
    return True


def save_tasks(tasks, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(tasks, file, indent=4)


def load_tasks(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def main():
    tasks = load_tasks(TASKS_FILE)

    while True:
        show_menu()
        choice = input('Choose an option: ').strip()
        if choice == '1':
            if add_task(tasks):
                save_tasks(tasks, TASKS_FILE)
        elif choice == '2':
            show_tasks(tasks)
        elif choice == '3':
            if complete_task(tasks):
                save_tasks(tasks, TASKS_FILE)
        elif choice == '4':
            if delete_task(tasks):
                save_tasks(tasks, TASKS_FILE)
        elif choice == '5':
            print('Goodbye')
            break
        else:
            print('Invalid option.')
            print()


if __name__ == '__main__':
    main()
