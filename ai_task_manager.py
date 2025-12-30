import os

FILE = "tasks.txt"
tasks = []

# Load saved tasks
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            for line in f:
                name, days, hours, imp, done = line.strip().split("|")
                tasks.append({
                    "name": name,
                    "days": int(days),
                    "hours": float(hours),
                    "importance": int(imp),
                    "done": done == "True",
                    "priority": 0
                })

# Save tasks to file
def save_tasks():
    with open(FILE, "w") as f:
        for t in tasks:
            f.write(f"{t['name']}|{t['days']}|{t['hours']}|{t['importance']}|{t['done']}\n")

# AI priority calculation
def calculate_priority(t):
    urgency = 10 / max(t["days"], 1)
    workload = t["hours"]
    importance = t["importance"] * 2
    t["priority"] = urgency + workload + importance

def prioritize():
    for t in tasks:
        calculate_priority(t)
    tasks.sort(key=lambda x: x["priority"], reverse=True)

# Add task
def add_task():
    name = input("Task name: ")
    days = int(input("Days until deadline: "))
    hours = float(input("Hours required: "))
    importance = int(input("Importance (1–5): "))

    tasks.append({
        "name": name,
        "days": days,
        "hours": hours,
        "importance": importance,
        "done": False,
        "priority": 0
    })
    save_tasks()
    print("Task added!\n")

# Show tasks
def show_tasks():
    prioritize()
    print("\nYour Tasks:")
    for i, t in enumerate(tasks, 1):
        status = "Completed" if t["done"] else "Pending"
        print(f"{i}. {t['name']} | Priority: {round(t['priority'],2)} | {status}")

# Mark task done
def mark_done():
    show_tasks()
    num = int(input("Enter task number to mark completed: "))
    tasks[num-1]["done"] = True
    save_tasks()
    print("Task marked as completed.")

# Reminders
def reminders():
    print("\nReminders:")
    for t in tasks:
        if not t["done"] and t["days"] <= 1:
            print("Urgent:", t["name"])

# Main program
load_tasks()

while True:
    print("\n--- AI Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Get Reminders")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        reminders()
    elif choice == "5":
        break
    else:
        print("Invalid option")
