from datetime import datetime

assignments = []

def add_assignment():
    print("\n--- Add Assignment ---")
    subject = input("Subject (e.g., Math, Physics): ").strip()
    
    if not subject:
        print("Subject cannot be empty!")
        return
    
    assignment_name = input("Assignment name: ").strip()
    
    if not assignment_name:
        print("Assignment name cannot be empty!")
        return
    
    while True:
        deadline_str = input("Deadline (YYYY-MM-DD): ").strip()
        try:
            deadline = datetime.strptime(deadline_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format! Use YYYY-MM-DD (e.g., 2025-12-25)")
    
    assignment = {
        "subject": subject,
        "name": assignment_name,
        "deadline": deadline,
        "added_on": datetime.now()
    }
    assignments.append(assignment)
    print(f"Assignment '{assignment_name}' added successfully!")


def view_assignments():
    if not assignments:
        print("\nNo assignments yet! Add one to get started.")
        return
    
    print("\n--- All Assignments ---")
    print(f"{'#':<3} {'Subject':<15} {'Assignment':<30} {'Deadline':<12}")
    print("-" * 65)
    
    for i, assignment in enumerate(assignments, 1):
        deadline_str = assignment["deadline"].strftime("%Y-%m-%d")
        print(f"{i:<3} {assignment['subject']:<15} {assignment['name']:<30} {deadline_str:<12}")


def show_upcoming_deadlines():
    if not assignments:
        print("\nNo assignments yet!")
        return
    
    # Calculate days remaining and sort
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    assignments_with_days = []
    for assignment in assignments:
        days_remaining = (assignment["deadline"].replace(hour=0, minute=0, second=0, microsecond=0) - today).days
        assignments_with_days.append({
            **assignment,
            "days_remaining": days_remaining
        })

    assignments_with_days.sort(key=lambda x: x["days_remaining"])
    
    print("\n--- Upcoming Deadlines ---")
    print(f"{'#':<3} {'Subject':<15} {'Assignment':<30} {'Deadline':<12} {'Days Left':<12}")
    print("-" * 75)
    
    for i, assignment in enumerate(assignments_with_days, 1):
        deadline_str = assignment["deadline"].strftime("%Y-%m-%d")
        days_left = assignment["days_remaining"]
        
        if days_left < 0:
            status = f"⚠️  OVERDUE ({abs(days_left)}d ago)"
        elif days_left == 0:
            status = "🔴 DUE TODAY"
        elif days_left <= 3:
            status = f"🟡 {days_left} day(s)"
        else:
            status = f"🟢 {days_left} day(s)"
        
        print(f"{i:<3} {assignment['subject']:<15} {assignment['name']:<30} {deadline_str:<12} {status:<12}")


def show_menu():
    """Display main menu."""
    print("\n===== Study Deadline Tracker =====")
    print("1. Add assignment")
    print("2. View assignments")
    print("3. Upcoming deadlines")
    print("4. Exit")
    print("=" * 35)


def main():
    print("\nWelcome to Study Deadline Tracker!\n")
    
    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            add_assignment()
        elif choice == "2":
            view_assignments()
        elif choice == "3":
            show_upcoming_deadlines()
        elif choice == "4":
            print("\nGoodbye! Stay on top of those deadlines!\n")
            break
        else:
            print("Invalid choice! Please select 1-4.")


if __name__ == "__main__":
    main()