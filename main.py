def show_menu():
    print('=== TASK MANAGER ===\n1. Add task\n2. Show tasks\n3. Complete task\n4. Delete task\n5. Exit\n')


def add_task(tasks):
    task = input('Enter task title: ').strip()
    if not task:
        print('Task title cannot be empty.\n')
        return
    tasks.append({'title': task,
                  'done': False})
    print('Task successfully added!\n')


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
        return
    tasks[index]['done'] = True
    print('Task successfully completed!')


def delete_task(tasks):
    index = get_task_index(tasks)
    if index is None:
        return
    tasks.pop(index)
    print('Task successfully deleted!')


def main():
    tasks = []

    while True:
        show_menu()
        choice = input('Choose an option: ').strip()
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            show_tasks(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print('Goodbye')
            break
        else:
            print('Invalid option.')
            print()


if __name__ == '__main__':
    main()
