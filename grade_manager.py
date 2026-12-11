# Grade manager

# A dictionary keeps each student's name unique while preserving insertion order.
students = {}


def get_grade(mark):
    """Return a letter grade for a mark from 0 to 100."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"


def add_student():
    """Add a student after validating their name and mark."""
    name = input("Enter the name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        mark = int(input("Enter the mark (0-100): ").strip())
    except ValueError:
        print("Invalid mark. Please enter a whole number from 0 to 100.")
        return

    if not 0 <= mark <= 100:
        print("Invalid mark. Please enter a number from 0 to 100.")
        return

    if name in students:
        print(f"{name} already exists. The existing mark was not changed.")
        return

    students[name] = mark
    print(f"Added {name} with mark {mark}.")


def show_results():
    """Display all students and summary statistics."""
    if not students:
        print("No students have been added yet.")
        return

    print("\n{:<20} {:>5} {:>5}".format("Name", "Mark", "Grade"))
    print("-" * 32)
    for name, mark in students.items():
        print("{:<20} {:>5} {:>5}".format(name, mark, get_grade(mark)))

    marks = list(students.values())
    print("\nClass average: {:.2f}".format(sum(marks) / len(marks)))
    print("Highest mark: {}".format(max(marks)))
    print("Lowest mark: {}".format(min(marks)))


def main():
    while True:
        choice = input(
            "\n[A]dd student, [S]how results, [Q]uit: "
        ).strip().lower()

        if choice in ("a", "add"):
            add_student()
        elif choice in ("s", "show"):
            show_results()
        elif choice in ("q", "quit", "e", "exit"):
            print("Exiting the program.")
            break
        else:
            print("Invalid option. Enter A, S, or Q.")


if __name__ == "__main__":
    main()
