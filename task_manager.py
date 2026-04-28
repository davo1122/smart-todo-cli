from storage import load_tasks, save_tasks
from datetime import datetime
from colorama import Fore, Style, init

init()

class TaskManager:
    def __init__(self):
        self.tasks = load_tasks()

    def add_task(self, title, priority, deadline):
        self.tasks.append({
            "title": title,
            "priority": priority,
            "done": False,
            "deadline": deadline
        })

    def get_deadline_status(self, deadline):
        if not deadline:
            return ""

        deadline_date = datetime.strptime(deadline, "%Y-%m-%d")
        now = datetime.now()

        diff = (deadline_date - now).days

        if diff < 0:
            return "⚠️ ПРОСРОЧЕНО"
        elif diff <= 2:
            return f"⏳ осталось {diff} дн."
        else:
            return ""

    def show_tasks(self):
        if not self.tasks:
            print("Нет задач")
            return

        priority_order = {"high": 0, "medium": 1, "low": 2}
        priority_colors = {
            "high": Fore.RED,
            "medium": Fore.YELLOW,
            "low": Fore.GREEN
        }

        def sort_key(task):
            priority = priority_order.get(task["priority"], 3)
            deadline = task.get("deadline") or "9999-12-31"
            return (priority, deadline)

        sorted_tasks = sorted(self.tasks, key=sort_key)

        for i, t in enumerate(sorted_tasks, 1):
            color = priority_colors.get(t["priority"], "")
            status = "✅" if t["done"] else "❌"
            deadline_info = self.get_deadline_status(t.get("deadline"))

            print(f"{color}{i}. {t['title']} [{t['priority']}] {status} {deadline_info}{Style.RESET_ALL}")

    def mark_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def save(self):
        save_tasks(self.tasks)