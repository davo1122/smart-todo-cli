from task_manager import TaskManager

tm = TaskManager()

while True:
    cmd = input("add/show/done/del/exit: ")

    if cmd == "add":
        title = input("Задача: ")
        priority = input("Приоритет (low/medium/high): ")
        deadline = input("Дедлайн (YYYY-MM-DD или пусто): ")

        tm.add_task(title, priority, deadline if deadline else None)
        tm.save()

    elif cmd == "show":
        tm.show_tasks()

    elif cmd == "done":
        i = int(input("Номер: ")) - 1
        tm.mark_done(i)
        tm.save()

    elif cmd == "del":
        i = int(input("Номер: ")) - 1
        tm.delete_task(i)
        tm.save()

    elif cmd == "exit":
        break