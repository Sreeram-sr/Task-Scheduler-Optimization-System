import csv
import heapq
import os
import matplotlib.pyplot as plt


# ==========================================
# TASK CLASS
# ==========================================

class Task:
    def __init__(self, name, priority, deadline, duration, profit):
        self.name = name
        self.priority = int(priority)
        self.deadline = int(deadline)
        self.duration = int(duration)
        self.profit = int(profit)

    def __str__(self):
        return (
            f"{self.name} | "
            f"Priority={self.priority} | "
            f"Deadline={self.deadline} | "
            f"Duration={self.duration} | "
            f"Profit={self.profit}"
        )


# ==========================================
# FUNCTION: LOAD TASKS FROM CSV
# ==========================================

def load_tasks_from_csv(file_path):
    tasks = []
    if not os.path.exists(file_path):
        return tasks

    with open(file_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            tasks.append(Task(
                name=row['Task'],
                priority=row['Priority'],
                deadline=row['Deadline'],
                duration=row['Duration'],
                profit=row['Profit']
            ))
    return tasks


# ==========================================
# FUNCTION: RUN GREEDY SCHEDULER
# ==========================================

def run_greedy_scheduler(tasks):
    # Sort tasks primarily by deadline (earliest deadline first)
    tasks.sort(key=lambda x: x.deadline)

    current_time = 0
    completed_tasks = []
    missed_tasks = []
    total_profit = 0
    timeline = []

    for task in tasks:
        if current_time + task.duration <= task.deadline:
            start_time = current_time
            current_time += task.duration
            end_time = current_time

            timeline.append(f"{start_time} -> {end_time} {task.name}")
            completed_tasks.append(task)
            total_profit += task.profit
        else:
            missed_tasks.append(task)

    print("\n===============================")
    print("       SCHEDULE TIMELINE       ")
    print("===============================")
    for slot in timeline:
        print(slot)

    print("\n===============================")
    print("        OUTPUT METRICS         ")
    print("===============================")
    print(f"Completed Tasks: {len(completed_tasks)}")
    print(f"Missed Tasks: {len(missed_tasks)}")
    print(f"Total Profit: ${total_profit}")

    if len(tasks) > 0:
        success_rate = (len(completed_tasks) / len(tasks)) * 100
        print(f"Success Rate: {success_rate:.2f}%")

    # Generate the physical report log file required in previous steps
    output_dir = "outputs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with open(os.path.join(output_dir, "report.txt"), "w") as report_file:
        report_file.write("=== OPTIMIZATION SYSTEM LOG ===\n")
        report_file.write(f"Completed Tasks: {len(completed_tasks)}\n")
        report_file.write(f"Missed Tasks: {len(missed_tasks)}\n")
        report_file.write(f"Total Profit: ${total_profit}\n")

    return len(tasks), len(completed_tasks), len(missed_tasks), total_profit


# ==========================================
# FUNCTION: GENERATE ANALYTICS CHARTS
# ==========================================

def generate_analytics_charts(total_tasks, completed_count, missed_count, total_profit):
    output_dir = "outputs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. Task Performance Bar Graph
    plt.figure(figsize=(6, 4))
    plt.bar(["Completed", "Missed"], [completed_count, missed_count], color=['green', 'red'])
    plt.title("Task Performance")
    plt.savefig(os.path.join(output_dir, "task_status_chart.png"))
    plt.close()

    # 2. Profit Chart Graph
    plt.figure(figsize=(6, 4))
    plt.bar(["Total Profit"], [total_profit], color='blue')
    plt.title("Total Profit Earned")
    plt.ylabel("Profit")
    plt.savefig(os.path.join(output_dir, "profit_chart.png"))
    plt.close()

    # 3. Scheduler Dashboard Summary Chart
    plt.figure(figsize=(8, 5))
    metrics = ["Tasks", "Completed", "Missed"]
    dashboard_values = [total_tasks, completed_count, missed_count]
    plt.bar(metrics, dashboard_values, color=['purple', 'green', 'red'])
    plt.title("Scheduler Dashboard")
    plt.savefig(os.path.join(output_dir, "dashboard_summary.png"))
    plt.close()

    print("\n[SUCCESS] All charts successfully updated inside 'outputs/' folder!")


# ==========================================
# MAIN INTERACTIVE MENU LOOP (PHASE 4)
# ==========================================

if __name__ == "__main__":
    csv_path = os.path.join("data", "tasks.csv")

    while True:
        print("\n=========================================")
        print("    TASK SCHEDULER OPTIMIZATION SYSTEM   ")
        print("=========================================")
        print("1. View Tasks")
        print("2. Run Scheduler")
        print("3. View Performance Report")
        print("4. Generate Charts")
        print("5. Exit")
        print("=========================================")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            loaded_tasks = load_tasks_from_csv(csv_path)
            if loaded_tasks:
                print("\n--- Loaded Tasks Details ---")
                for t in loaded_tasks:
                    print(t)
            else:
                print("\n[ERROR] No tasks discovered. Check your data/tasks.csv file.")

        elif choice == "2":
            loaded_tasks = load_tasks_from_csv(csv_path)
            if loaded_tasks:
                run_greedy_scheduler(loaded_tasks)
            else:
                print("\n[ERROR] Cannot execute scheduler without task data.")

        elif choice == "3":
            report_path = os.path.join("outputs", "report.txt")
            if os.path.exists(report_path):
                print("\n--- Current Performance Report ---")
                with open(report_path, "r") as f:
                    print(f.read())
            else:
                print("\n[INFO] No report found. Please run Option 2 first to compile a simulation.")

        elif choice == "4":
            loaded_tasks = load_tasks_from_csv(csv_path)
            if loaded_tasks:
                # Re-calculate on the fly to push true values into the chart module
                total, comp, miss, profit = run_greedy_scheduler(loaded_tasks)
                generate_analytics_charts(total, comp, miss, profit)
            else:
                print("\n[ERROR] Cannot generate charts without task data.")

        elif choice == "5":
            print("\nThank you for using the Task Scheduler System. Goodbye!")
            break

        else:
            print("\n[INVALID SELECTION] Please enter a valid number from 1 to 5.")